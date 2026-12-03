# CronosSystem

### Sistema de gerenciamento e geração automatizada de horários escolares

O CronosSystem é uma aplicação web desenvolvida com o objetivo de automatizar o processo de criação de grades horárias escolares, considerando a disponibilidade dos professores, a distribuição de aulas, a carga horária e as regras específicas de organização dos períodos letivos.

A solução busca reduzir o trabalho manual envolvido na elaboração dos horários, proporcionando maior organização, consistência e praticidade para as instituições de ensino.

O sistema foi desenvolvido como Trabalho de Conclusão de Curso do Técnico em Desenvolvimento de Sistemas, envolvendo integração entre diferentes tecnologias, desenvolvimento de serviços e aplicação de regras de negócio.

---

## 1. Objetivos do projeto

O principal objetivo do CronosSystem é oferecer uma ferramenta capaz de auxiliar instituições de ensino na organização de seus horários escolares.

Entre os objetivos específicos estão:

- Automatizar a distribuição de aulas entre turmas e professores.
- Considerar a disponibilidade individual dos professores.
- Respeitar as cargas horárias e restrições de cada profissional.
- Identificar conflitos e incompatibilidades na distribuição dos horários.
- Gerar planilhas organizadas para utilização administrativa.
- Facilitar o gerenciamento de escolas, professores, disciplinas e turmas.
- Centralizar as informações e simplificar o processo de manutenção dos horários.

## 2. Funcionalidades

### Gerenciamento de instituições

- Cadastro e organização de instituições de ensino.
- Controle de acesso individualizado por instituição.
- Separação dos registros de cada escola.

### Gerenciamento de professores

- Cadastro de professores.
- Associação de disciplinas lecionadas.
- Configuração de disponibilidade semanal.
- Identificação visual por cores.
- Controle de carga horária.

### Gerenciamento de disciplinas

- Cadastro de disciplinas e respectivas siglas.
- Associação das disciplinas às turmas.
- Definição da quantidade de aulas semanais.

### Gerenciamento de turmas

- Cadastro e organização de turmas.
- Configuração dos turnos de funcionamento.
- Distribuição das disciplinas e respectivas aulas.
- Suporte a divisões de turmas em grupos A e B.

### Geração automatizada de horários

O sistema utiliza um serviço desenvolvido em Python para processar as informações cadastradas e realizar a distribuição das aulas.

Durante o processamento, são consideradas as restrições de disponibilidade dos professores, os horários das turmas e as demais regras de organização.

### Identificação de conflitos

Quando determinadas aulas não podem ser distribuídas conforme as restrições cadastradas, o sistema apresenta os conflitos identificados, seus respectivos motivos e possíveis alternativas de resolução.

### Exportação de planilhas

As grades geradas são disponibilizadas em arquivos Excel, organizados em diferentes abas:

- **Grade:** distribuição completa das aulas, professores, disciplinas, intervalos e divisões.
- **Grade do módulo noturno:** organização específica das turmas do módulo noturno.
- **Erros:** identificação das aulas não alocadas e seus respectivos motivos.
- **Solução sugerida:** apresentação de uma possível distribuição alternativa.
- **Ajustes da solução:** indicação das alterações necessárias nas disponibilidades dos professores.

### Histórico de planilhas

O sistema mantém um histórico das 30 planilhas mais recentes, permitindo consultar e realizar novos downloads dos arquivos gerados.

---

## 3. Arquitetura e tecnologias

O CronosSystem utiliza uma arquitetura dividida em componentes, separando a interface de utilização, o processamento das regras de negócio e o serviço responsável pela geração das grades.

| Componente | Tecnologias | Porta |
|---|---|---|
| Frontend | HTML5, CSS3, JavaScript e Bootstrap 5 | 5500 |
| Backend | Java 21, Spring Boot 4 | 8080 |
| Segurança | Spring Security e JWT | 8080 |
| Persistência | Spring Data JPA e MySQL 8 | 3306 |
| Migrações | Flyway | — |
| Gerador | Python 3 e Flask | 5000 |
| Planilhas | OpenPyXL | — |

### Estrutura do projeto

```text
CronosSystem/
│
├── Auth/
│   └── Interface web
│
├── backend/
│   └── cronosystem/
│       └── API Java e regras de negócio
│
├── gerador/
│   └── Serviço Python e geração de planilhas
│
├── img/
│   └── Recursos visuais
│
├── Manual-Inicializacao.md
├── Manual-Inicializacao-Sistema-de-Horas.pdf
├── Notas-de-Atualizacao.md
├── README.md
└── index.html
```

### Comunicação entre os componentes

A aplicação funciona por meio da integração entre os serviços Java e Python.

1. O usuário acessa a interface web e realiza as operações disponíveis.
2. O frontend envia requisições à API desenvolvida em Java.
3. O backend realiza as validações, aplica as regras de negócio e gerencia os dados.
4. O serviço Python recebe o token de autenticação e consulta as informações necessárias por meio da API Java.
5. O gerador processa os dados e realiza a distribuição das aulas.
6. O resultado é disponibilizado em uma planilha Excel.
7. O sistema permite consultar e baixar os arquivos gerados.

### Organização dos dados

O banco de dados utiliza MySQL 8 para armazenar as informações da aplicação.

O controle de acesso considera a instituição associada ao usuário autenticado. As principais entidades possuem identificação da escola, permitindo que o backend restrinja as consultas e operações aos registros correspondentes.

As alterações estruturais do banco são organizadas por meio do Flyway.

---

## 4. Regras de geração dos horários

A distribuição das aulas considera um conjunto de restrições para garantir a consistência das grades produzidas.

Entre as principais regras implementadas estão:

- Um professor somente pode receber aulas nos horários em que declarou disponibilidade.
- Um professor não pode estar associado a duas turmas no mesmo horário.
- Deve ser respeitado o intervalo mínimo de 11 horas entre jornadas consecutivas.
- A carga horária semanal não pode ultrapassar o limite configurado, considerando o máximo de 44 aulas.
- O limite diário de aulas por professor é de 8.
- As turmas devem respeitar seus respectivos turnos de funcionamento.
- Os horários do módulo noturno são organizados em blocos de duas aulas.
- Um professor não pode receber simultaneamente um bloco do módulo noturno e uma aula do noturno comum.
- Somente os dias letivos configurados pelo sistema são considerados, de segunda-feira a sábado.
- Aulas consecutivas da mesma disciplina e professor podem ser organizadas como aulas duplas.
- Os intervalos interrompem a sequência de aulas duplas.
- As divisões de turmas permitem a distribuição simultânea de disciplinas diferentes para os grupos A e B.

Quando as restrições impedem a distribuição de determinadas aulas, o sistema apresenta os problemas encontrados e disponibiliza alternativas para ajustes.

---

## 5. Segurança

A aplicação possui mecanismos de autenticação, controle de acesso e proteção das informações armazenadas.

Entre os recursos documentados estão:

- Autenticação utilizando JSON Web Token (JWT).
- Assinatura de tokens utilizando HS256.
- Expiração dos tokens após oito horas.
- Armazenamento de senhas utilizando BCrypt.
- Controle de acesso por instituição.
- Restrição das rotas administrativas.
- Bloqueio temporário após cinco tentativas consecutivas de autenticação malsucedidas.
- Validação dos arquivos enviados ao histórico.
- Limitação de tamanho dos arquivos Excel enviados.
- Tratamento de textos para evitar execução indevida de conteúdo.
- Proteção contra interpretação de dados cadastrados como fórmulas nas planilhas.

A chave de assinatura JWT deve ser configurada por meio da variável de ambiente `JWT_SECRET`, evitando seu armazenamento diretamente no código-fonte.

**Recomendação:** utilize exclusivamente credenciais próprias e dados fictícios ou anonimizados nos ambientes de demonstração. Informações pessoais e credenciais de acesso não devem ser publicadas no repositório.

---

## 6. Requisitos para execução

Para executar o projeto localmente, são necessários:

- Java 21.
- Python 3.
- MySQL 8.
- Maven ou Maven Wrapper.
- Navegador atualizado.

Também é necessário configurar as variáveis de ambiente e os parâmetros de conexão com o banco de dados conforme o ambiente utilizado.

---

## 7. Instalação e execução

O procedimento completo de configuração está disponível no arquivo `Manual-Inicializacao.md`.

Abaixo está um resumo das etapas de inicialização.

### 7.1. Banco de dados

Inicie o serviço MySQL e configure a conexão utilizada pelo backend.

As migrações do banco são executadas por meio do Flyway.

### 7.2. Backend Java

Acesse o diretório do backend:

```bash
cd backend/cronosystem
```

Configure a variável de ambiente responsável pela assinatura dos tokens.

No PowerShell:

```powershell
$env:JWT_SECRET = "sua-chave-privada-com-pelo-menos-32-caracteres"
```

Inicie a aplicação:

```powershell
.\mvnw.cmd spring-boot:run
```

A API utiliza a porta 8080.

### 7.3. Gerador Python

Acesse o diretório do gerador:

```bash
cd gerador
```

Instale as dependências:

```bash
py -m pip install -r requirements.txt
```

Inicie o serviço:

```bash
py app.py
```

O serviço Python utiliza a porta 5000.

### 7.4. Frontend

Na pasta imediatamente acima do diretório do projeto, execute:

```bash
py -m http.server 5500
```

Acesse pelo navegador:

```text
http://localhost:5500/Sistema-de-horas/
```

O endereço considera a pasta do projeto com o nome `Sistema-de-horas`. Caso o diretório local tenha outro nome, ajuste o caminho correspondente.

---

## 8. Testes

O projeto possui testes automatizados para os componentes backend e gerador.

### Backend Java

Acesse o diretório:

```bash
cd backend/cronosystem
```

Execute:

```powershell
.\mvnw.cmd test
```

Os testes do backend utilizam o banco H2 em memória, dispensando a necessidade de manter o MySQL em execução durante essa etapa.

### Gerador Python

Acesse o diretório:

```bash
cd gerador
```

Execute:

```bash
py -m unittest discover -s tests
```

Os testes permitem verificar o comportamento dos componentes e auxiliar na identificação de problemas durante o desenvolvimento.

---

## 9. Documentação complementar

O repositório possui materiais complementares para auxiliar na compreensão e utilização do sistema.

| Arquivo | Descrição |
|---|---|
| `Manual-Inicializacao.md` | Instruções de configuração e execução |
| `Manual-Inicializacao-Sistema-de-Horas.pdf` | Manual complementar de inicialização |
| `Notas-de-Atualizacao.md` | Registro de alterações e correções |

---

## 10. Equipe e responsabilidades

O CronosSystem foi desenvolvido de forma colaborativa, com a divisão das principais responsabilidades entre os integrantes da equipe.

| Integrante | Responsabilidades |
|---|---|
| Enzo Guerato | Desenvolvimento do backend Java e do serviço Python |
| Felipe Sobrinho | Elaboração e organização da documentação |
| Miguel Pelegrin | Desenvolvimento do frontend e colaboração no serviço Python |

O desenvolvimento ocorreu em etapas, com integração entre as diferentes partes da aplicação e colaboração entre os integrantes quando necessário.

### Contribuições individuais

**Enzo Guerato**

Responsável pelo desenvolvimento do backend em Java e pelo serviço de geração em Python, trabalhando na implementação das funcionalidades, regras de processamento e integração entre os componentes.

**Felipe Sobrinho**

Responsável pela documentação do projeto, contribuindo para a organização das informações técnicas e dos materiais de orientação.

**Miguel Pelegrin**

Responsável pelo desenvolvimento da interface frontend e colaborador no desenvolvimento do serviço Python.

---

## 11. Origem do repositório

Este repositório é um fork do projeto [Sistema de Horas](https://github.com/MiguelPelegrin/Sistema-de-horas), desenvolvido originalmente por Miguel Pelegrin.

A versão atual contempla o desenvolvimento realizado pela equipe, incluindo alterações, implementações e contribuições distribuídas entre os integrantes.

O histórico de commits permite acompanhar a evolução do código-fonte.

---

## 12. Considerações finais

O CronosSystem representa a aplicação prática de conhecimentos de Desenvolvimento de Sistemas em uma solução voltada a uma necessidade real do ambiente escolar.

Durante sua construção, foram trabalhados conceitos de desenvolvimento backend, integração entre serviços, manipulação de dados, persistência, autenticação, geração automatizada de documentos e desenvolvimento de interfaces web.

Além dos aspectos técnicos, o projeto proporcionou experiência com divisão de responsabilidades, colaboração e integração de diferentes componentes de software.

---

<p align="center">
  <strong>CronosSystem</strong><br>
  Sistema de gerenciamento e geração automatizada de horários escolares.
</p>
