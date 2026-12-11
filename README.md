# Gestão de Equipamentos

Sistema web desenvolvido para realizar o gerenciamento e o controle de equipamentos, permitindo o cadastro, a consulta, a edição e a exclusão de registros.

## Visão Geral

O projeto tem como principal objetivo demonstrar a integração de diferentes tecnologias em uma solução completa, abrangendo desenvolvimento de software, infraestrutura própria, conteinerização, segurança e automação de implantação (CI/CD).

A aplicação utiliza Python e FastAPI no backend, JavaScript, HTML5 e CSS3 no frontend e PostgreSQL para persistência dos dados.

A infraestrutura utiliza Docker, Docker Compose e Nginx, hospedada em servidor próprio com Ubuntu Server e acesso externo protegido por HTTPS.

O processo de implantação é automatizado por meio do GitHub Actions, integrando o repositório GitHub ao servidor de produção.

## Arquitetura e Integração Tecnológica

A solução foi estruturada em componentes independentes, integrados por meio de containers Docker e orquestrados pelo Docker Compose.

### Componentes da aplicação

- **Frontend:** interface desenvolvida com HTML5, CSS3 e JavaScript.
- **Backend:** API desenvolvida em Python utilizando FastAPI.
- **Banco de dados:** PostgreSQL, responsável pela persistência das informações.
- **Nginx:** responsável pela entrega dos arquivos do frontend e pelo proxy reverso das requisições destinadas à API.
- **Docker:** utilizado para conteinerização dos serviços.
- **Docker Compose:** responsável pela integração e execução dos containers.

### Comunicação entre os componentes

O Nginx recebe as requisições dos usuários, disponibiliza a interface web e encaminha as chamadas da API ao backend FastAPI.

O JavaScript realiza a comunicação com a API, enquanto o backend processa as operações e interage com o PostgreSQL para armazenar e recuperar os dados.

## Infraestrutura e Hospedagem

A aplicação está hospedada em um servidor próprio, utilizando Ubuntu Server como sistema operacional.

A infraestrutura foi configurada para disponibilizar os serviços na internet, utilizando:

- **Ubuntu Server:** ambiente operacional do servidor.
- **Docker e Docker Compose:** execução e gerenciamento dos serviços conteinerizados.
- **Nginx:** gerenciamento das requisições HTTP e HTTPS.
- **No-IP:** DNS dinâmico para manter o acesso por meio de um domínio, mesmo com alterações no endereço IP público.
- **Let's Encrypt:** emissão de certificados digitais para habilitar HTTPS.

A infraestrutura possui configuração de acesso externo e comunicação protegida por HTTPS, sem exposição de detalhes operacionais ou informações sensíveis do ambiente.

## Integração Contínua e Deploy Automatizado (CI/CD)

O projeto utiliza Git e GitHub para controle de versão e gerenciamento do código-fonte.

O processo de implantação foi automatizado utilizando GitHub Actions, integrando o repositório ao servidor de produção.

### Fluxo de implantação

1. Desenvolvimento e alterações no ambiente local.
2. Envio das alterações para o GitHub.
3. Criação e revisão de Pull Requests.
4. Integração das alterações à branch principal (`main`).
5. Acionamento automático do workflow do GitHub Actions.
6. Conexão segura com o servidor por meio de SSH.
7. Atualização e implantação da aplicação no ambiente de produção.

Esse processo permite que alterações integradas à branch principal sejam implantadas automaticamente, reduzindo intervenções manuais e tornando o processo de publicação mais consistente.

## Estrutura do Projeto

O repositório está organizado em diretórios que separam as responsabilidades da aplicação, infraestrutura e automação de implantação.
```text
gestao-equipamentos/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
├── docs/
│   └── images/
│       ├── 01-tela-principal.png
│       ├── 02-cadastro.png
│       ├── 03-edicao.png
│       └── 04-resultado_final.png
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── main.py
│   │   └── models.py
│   ├── .dockerignore
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── css/
│   │   └── style.css
│   └── index.html
│
├── nginx/
│   ├── Dockerfile
│   └── default.conf
│
├── .gitignore
├── docker-compose.yml
└── README.md
```

### Principais diretórios e arquivos

- **backend/app:** código da aplicação, modelos e conexão com o banco de dados.
- **backend/Dockerfile:** definição da imagem Docker do backend.
- **frontend:** arquivos da interface web.
- **nginx:** configuração do servidor web e proxy reverso.
- **docker-compose.yml:** definição e integração dos serviços.
- **.github/workflows/deploy.yml:** configuração do deploy automatizado.
- **.gitignore:** define arquivos e diretórios ignorados pelo Git.
- **.dockerignore:** controla os arquivos enviados ao contexto de construção da imagem Docker.

Arquivos locais, como `.env`, ambientes virtuais e arquivos temporários, são mantidos fora do repositório.


## Demonstração

A aplicação está disponível publicamente, permitindo visualizar o sistema em funcionamento.

**Acessar aplicação:** [Gestão de Equipamentos](https://gestao-lab.gotdns.ch)

### Interface do sistema

A aplicação disponibiliza operações de cadastro, consulta, edição e exclusão de equipamentos por meio de uma interface web.

**Tela principal**

![Tela principal](docs/images/01-tela-principal.png)

**Cadastro de equipamento**

![Cadastro](docs/images/02-cadastro.png)

**Edição de equipamento**

![Atualização](docs/images/03-edicao.png)

**Resultado final**

![Resultado final](docs/images/04-resultado_final.png)


## Contato

Gostou do projeto ou deseja conversar sobre desenvolvimento, tecnologia ou oportunidades profissionais?

Entre em contato:

📧 **E-mail:** eduardomartineznunes@gmail.com