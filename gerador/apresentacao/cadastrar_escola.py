import json
import os
import sys
from pathlib import Path

import requests


API_BACKEND = os.environ.get("CRONOS_BACKEND", "http://localhost:8080")

ADMIN_EMAIL = os.environ.get("CRONOS_ADMIN_EMAIL", "admin@cronos.com")
ADMIN_SENHA = os.environ.get("CRONOS_ADMIN_SENHA", "admin123")

ESCOLA_RESPONSAVEL = "Coordenação ETEC Cidade do Livro"
ESCOLA_EMAIL = os.environ.get("CRONOS_ESCOLA_EMAIL", "cidadedolivro@cronos.com")
ESCOLA_SENHA = os.environ.get("CRONOS_ESCOLA_SENHA", "Cidade@2026")

ARQUIVO_DADOS = Path(__file__).with_name("etec_cidade_do_livro.json")


class ErroCadastro(Exception):
    pass


def enviar(metodo, caminho, token=None, corpo=None):
    cabecalhos = {"Authorization": f"Bearer {token}"} if token else {}

    try:
        resposta = requests.request(
            metodo,
            f"{API_BACKEND}{caminho}",
            headers=cabecalhos,
            json=corpo,
            timeout=30
        )
    except requests.RequestException:
        raise ErroCadastro("Não foi possível conectar ao backend Java (porta 8080).")

    if not resposta.ok:
        try:
            mensagem = resposta.json().get("mensagem") or resposta.text
        except ValueError:
            mensagem = resposta.text
        raise ErroCadastro(f"{metodo} {caminho} respondeu {resposta.status_code}: {mensagem}")

    return resposta.json() if resposta.content else None


def entrar(email, senha):
    return enviar("POST", "/auth/login", corpo={"email": email, "senha": senha})["token"]


def criar_escola(token_admin, escola):
    existentes = enviar("GET", "/admin/escola", token_admin)

    if any(e["email"].lower() == ESCOLA_EMAIL.lower() for e in existentes):
        raise ErroCadastro(
            f"A escola com o e-mail {ESCOLA_EMAIL} já está cadastrada. "
            "Apague o banco ou use outro e-mail em CRONOS_ESCOLA_EMAIL."
        )

    enviar("POST", "/admin/escola", token_admin, {
        "nomeEscola": escola["nome"],
        "coordenacao": escola["coordenacao"],
        "nome": ESCOLA_RESPONSAVEL,
        "email": ESCOLA_EMAIL,
        "senha": ESCOLA_SENHA
    })


def cadastrar_materias(token, materias):
    ids = {m["nome"]: m["id"] for m in enviar("GET", "/materia", token)}

    for materia in materias:
        if materia["nome"] not in ids:
            ids[materia["nome"]] = enviar("POST", "/materia", token, materia)["id"]

    return ids


def cadastrar_professores(token, professores, materias):
    for professor in professores:
        salvo = enviar("POST", "/prof", token, {
            "nome": professor["nome"],
            "chm": professor["chm"],
            "cor": professor["cor"]
        })

        for nome in professor["materias"]:
            enviar("POST", "/materia-prof", token, {
                "prof": {"id": salvo["id"]},
                "materia": {"id": materias[nome]}
            })

        enviar("POST", f"/disp-prof/professor/{salvo['id']}", token, professor["disponibilidade"])
        print(f"  {professor['nome']}: {len(professor['materias'])} matérias")


def cadastrar_turmas(token, turmas, materias):
    for turma in turmas:
        salva = enviar("POST", "/turma", token, {"nome": turma["nome"], "turno": turma["turno"]})

        for disciplina in turma["disciplinas"]:
            enviar("POST", "/turma-materia", token, {
                "turma": {"id": salva["id"]},
                "materia": {"id": materias[disciplina["materia"]]},
                "qtdAulas": disciplina["qtdAulas"]
            })

        for materia_a, materia_b in turma["divisoes"]:
            enviar("POST", "/divisao", token, {
                "turma": {"id": salva["id"]},
                "materiaA": {"id": materias[materia_a]},
                "materiaB": {"id": materias[materia_b]}
            })

        print(f"  {turma['nome']}: {len(turma['disciplinas'])} disciplinas, {len(turma['divisoes'])} divisões")


def main():
    dados = json.loads(ARQUIVO_DADOS.read_text(encoding="utf-8"))

    print("Entrando como administrador...")
    token_admin = entrar(ADMIN_EMAIL, ADMIN_SENHA)

    print(f"Criando a escola {dados['escola']['nome']}...")
    criar_escola(token_admin, dados["escola"])

    token = entrar(ESCOLA_EMAIL, ESCOLA_SENHA)
    enviar("PUT", "/escola", token, dados["escola"])

    print(f"Cadastrando {len(dados['materias'])} matérias...")
    materias = cadastrar_materias(token, dados["materias"])

    print(f"Cadastrando {len(dados['professores'])} professores...")
    cadastrar_professores(token, dados["professores"], materias)

    print(f"Cadastrando {len(dados['turmas'])} turmas...")
    cadastrar_turmas(token, dados["turmas"], materias)

    print(f"\nPronto! Entre no sistema com {ESCOLA_EMAIL}.")


if __name__ == "__main__":
    try:
        main()
    except ErroCadastro as erro:
        print(f"Erro: {erro}")
        sys.exit(1)
