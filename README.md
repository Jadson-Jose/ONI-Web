# 🛰️ ONI WEB - Documentação Oficial

**Versão:** 1.0
**Stack** Python, FastAPI, PostgreSQL, HTML/CSS/JS, Sockets, Estrutura Customizada.

## 📖 Sumário

- [Visão Geral do Projeto](#-visão-geral-do-projeto)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura de Diretórios](#-estrutura-de-diretórios)
- [Backend (API ONI)](#-backend-api-oni)
- [Banco de Dados](#-banco-de-dados)
- [Modelos Criados](#-modelos-criados)
- [Servidor Web Customizado (Sockets)](#-servidor-web-customizado-sockets)
- [Sistema de Arquivos Estáticos](#-sistema-de-arquivos-estáticos)
- [Primeiras Rotas HTML](#-primeiras-rotas-html)
- [Roadmap](#-roadmap)
- [Próximos Passos](#-próximos-passos)

---

## 🛰️ Visão Geral do Projeto

O **ONI WEB** é uma plataforma completa baseada no unverso de _Halo_.

O sistema possui:

- Servidor web próprio (Python + Sockets)
- Sistema de arquivos estáticos (CSS, JS, imagens)
- Templates HTML
- API robusta em FastAPI
- Banco de dados postgreSQL

## **Futuro** sistema de busca, páginas dinâmicas, painel administrativo e recursos da lore de Halo.

## 🧩 Arquitetura do Sistema

```
┌────────────────────────┐
│        FRONTEND        │
│     HTML / CSS / JS    │
└──────────┬─────────────┘
           │ (GET)
┌──────────▼─────────────┐
│  Custom Python Server  │
│   (Socket HTTP Server) │
└──────────┬─────────────┘
           │ /static/*
           │ /templates/*
┌──────────▼─────────────┐
│       FastAPI (API)    │
│     JSON Endpoints     │
└──────────┬─────────────┘
           │ SQLAlchemy
┌──────────▼─────────────┐
│     PostgreSQL DB      │
└────────────────────────┘
```

---

## 🔧 Tecnologias Utilizadas

| Componente     | Tecnologia        |
| -------------- | ----------------- |
| Frontend       | HTML, CSS, JS     |
| Servidor Web   | Python + Sockets  |
| API            | FastAPI           |
| Banco de Dados | PostgreSQL        |
| ORM            | SQLAlchemy        |
| Testes         | Pytest (futuro)   |
| Documentação   | Markdown (README) |

---

## 📁 Estrutura de Diretórios

````
Hoje
Qual o mometo ideal para se criar a domentação de um projeto assim que acaba ele ou no decorrer de sua construção
📘 Documentação de projetos: quando criar?

A documentação é parte essencial de qualquer projeto, mas o momento ideal para criá-la depende do objetivo e do tipo de projeto. Veja os dois cenários principais:

🛠️ Durante a construção do projeto
Benefícios:

Registro contínuo de decisões, mudanças e aprendizados.

Facilita a comunicação entre membros da equipe.

Evita esquecimento de detalhes técnicos ou funcionais.

Permite que novos integrantes entendam rapidamente o andamento.

Exemplo prático: em projetos de software, escrever documentação junto com o código (como README, comentários, diagramas) garante que ela esteja sempre atualizada.

✅ Após a conclusão do projeto
Benefícios:

Visão consolidada e organizada do resultado final.

Evita retrabalho em caso de mudanças durante o desenvolvimento.

Útil para relatórios finais, manuais de uso ou entrega ao cliente.

Riscos: pode haver perda de informações importantes se não foram registradas durante o processo.

🎯 Melhor prática
O ideal é combinar os dois momentos:

Criar documentação mínima e contínua durante o desenvolvimento (decisões, requisitos, arquitetura, instruções de uso).

Finalizar com uma documentação consolidada ao término do projeto, revisando e organizando tudo para entrega ou manutenção futura.

👉 Em resumo: documentar no decorrer da construção é essencial para não perder informações, e ao final serve para consolidar e formalizar.

Quer que eu monte um modelo prático de documentação (com tópicos e estrutura) que você pode aplicar em qualquer projeto?

🛰️ ONI Web — Documentação Oficial Versão: 1.0 Stack: Python, FastAPI, PostgreSQL, HTML/CSS/JS, Sockets, Estrutura Customizada 📖 Sumário Visão Geral do Projeto Arquitetura do Sistema Tecnologias Utilizadas Estrutura de Diretórios Backend (API ONI) Banco de Dados Modelos Criados Servidor Web Customizado (Sockets) Sistema de Arquivos Estáticos Primeiras Rotas HTML Roadmap Como Rodar o Projeto Próximos Passos 🛰️ Visão Geral do Projeto O ONI Web é uma plataforma completa baseada no universo de Halo, parte do projeto maior da ONI (Office of Naval Intelligence). O sistema possui: Um servidor web próprio, escrito com sockets em Python Um sistema completo de arquivos estáticos (CSS, JS, imagens) Templates HTML Uma API robusta em FastAPI Banco de dados PostgreSQL Futuramente: sistema de busca, páginas dinâmicas, painel administrativo e recursos da lore completa de Halo. Essa documentação cobre tudo que foi implementado até agora, com alta qualidade e padrão profissional. 🧩 Arquitetura do Sistema ┌────────────────────────┐ │ FRONTEND │ │ HTML / CSS / JS │ └──────────┬─────────────┘ │ (GET) ┌──────────▼─────────────┐ │ Custom Python Server │ │ (Socket HTTP Server) │ └──────────┬─────────────┘ │ /static/* │ /templates/* ┌──────────▼─────────────┐ │ FastAPI (API) │ │ JSON Endpoints │ └──────────┬─────────────┘ │ SQLAlchemy ┌──────────▼─────────────┐ │ PostgreSQL DB │ └────────────────────────┘ 🔧 Tecnologias Utilizadas Componente Tecnologia Frontend HTML, CSS, JS Servidor Web Python + Sockets API FastAPI Banco de Dados PostgreSQL ORM SQLAlchemy Testes Pytest (futuro) Documentação Markdown (README) 📁 Estrutura de Diretórios oni_web/ │ ├── oni_api/ # Backend (FastAPI) │ ├── app/ │ │ ├── database.py # Conexão PostgreSQL │ │ ├── models/ # Modelos SQLAlchemy │ │ ├── routers/ # Endpoints │ │ ├── schemas/ # Pydantic │ │ ├── main.py # EntryPoint da API │ │ └── __init__.py │ └── venv/ │ ├── templates/ # Páginas HTML │ ├── index.html │ ├── about.html │ ├── lore.html │ └── projects.html │ ├── static/ # Arquivos estáticos │ ├── css/ │ │ └── style.css │ ├── js/ │ └── images/ │ ├── server.py # Servidor Web customizado └── README.md # Documentação (este arquivo) ⚙️ Backend (API ONI) A API foi criada seguindo uma estrutura modular: Models Schemas Routers Database Isso garante organização e escalabilidade. 🗄️ Banco de Dados Usuário e Banco criados: CREATE USER oni_user WITH PASSWORD '285903'; CREATE DATABASE oni_web OWNER oni_user; GRANT ALL PRIVILEGES ON DATABASE oni_web TO oni_user; Conexão utilizada: DATABASE_URL = "postgresql://oni_user:285903@localhost:5432/oni_web" 🧱 Modelos Criados Criamos as principais entidades do universo Halo para armazenar o conteúdo da lore: ✔ Faction ✔ Species ✔ Character ✔ Planet ✔ Event Exemplo do Faction: class Faction(Base): __tablename__ = "factions" id = Column(Integer, primary_key=True, index=True) name = Column(String, unique=True, nullable=False) description = Column(Text, nullable=True) created_at = Column(DateTime, default=datetime.utcnow) Cada entidade possui: Primary Key Campos textuais Datas Relacionamentos 🌐 Servidor Web Customizado (Sockets) O servidor criado em server.py: Lê requisições HTTP na mão Serve templates HTML Serve arquivos estáticos Trata rotas básicas Trecho principal: if route.startswith("/static/"): real_path = route.lstrip("/") content, mime_type = load_static(real_path) 🎨 Sistema de Arquivos Estáticos O projeto já tem: CSS inicial Sistema completo de leitura MIME Suporte para imagens, JS, ícones etc. 🧩 Primeiras Rotas HTML ✔ / — Home ✔ /about — Sobre a ONI ✔ /lore — Lore Halo ✔ /projects — Projetos da ONI 🧭 Roadmap 1️⃣ Bancos e Models (FINALIZANDO) Criar DB Criar usuário Criar Models Criar relações Popular dados iniciais (seed) 2️⃣ API com FastAPI Criar endpoints CRUD Criar documentação automática Implementar sistema de busca 3️⃣ HTML Dinâmico Consumir API no frontend Criar páginas dinâmicas 4️⃣ Painel Administrativo CRUD para inserir lore Gerenciar conteúdo do site 5️⃣ Docker Dockerizar API + DB + Web server 🚀 Como Rodar o Projeto 1. Ativar virtualenv cd oni_api source venv/bin/activate 2. Rodar API uvicorn app.main:app --reload 3. Rodar servidor web python3 server.py como criar essa documentação com markdons no arquivo readme de um projeto
Perfeito 🚀! O que você já escreveu é praticamente a base de um README.md profissional. Para transformar isso em um arquivo Markdown bem estruturado, basta aplicar a sintaxe correta de títulos, listas, tabelas e blocos de código. Vou te mostrar como ficaria:

markdown
# 🛰️ ONI Web — Documentação Oficial

**Versão:** 1.0
**Stack:** Python, FastAPI, PostgreSQL, HTML/CSS/JS, Sockets, Estrutura Customizada

---

## 📖 Sumário
- [Visão Geral do Projeto](#-visão-geral-do-projeto)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura de Diretórios](#-estrutura-de-diretórios)
- [Backend (API ONI)](#️-backend-api-oni)
- [Banco de Dados](#-banco-de-dados)
- [Modelos Criados](#-modelos-criados)
- [Servidor Web Customizado (Sockets)](#-servidor-web-customizado-sockets)
- [Sistema de Arquivos Estáticos](#-sistema-de-arquivos-estáticos)
- [Primeiras Rotas HTML](#-primeiras-rotas-html)
- [Roadmap](#-roadmap)
- [Como Rodar o Projeto](#-como-rodar-o-projeto)
- [Próximos Passos](#-próximos-passos)

---

## 🛰️ Visão Geral do Projeto
O **ONI Web** é uma plataforma completa baseada no universo de *Halo*, parte do projeto maior da **ONI (Office of Naval Intelligence)**.

O sistema possui:
- Servidor web próprio (Python + sockets)
- Sistema de arquivos estáticos (CSS, JS, imagens)
- Templates HTML
- API robusta em FastAPI
- Banco de dados PostgreSQL

**Futuro:** sistema de busca, páginas dinâmicas, painel administrativo e recursos da lore completa de Halo.

---

## 🧩 Arquitetura do Sistema
```
┌────────────────────────┐
│        FRONTEND        │
│     HTML / CSS / JS    │
└──────────┬─────────────┘
           │ (GET)
┌──────────▼─────────────┐
│  Custom Python Server  │
│   (Socket HTTP Server) │
└──────────┬─────────────┘
           │ /static/*
           │ /templates/*
┌──────────▼─────────────┐
│       FastAPI (API)    │
│     JSON Endpoints     │
└──────────┬─────────────┘
           │ SQLAlchemy
┌──────────▼─────────────┐
│     PostgreSQL DB      │
└────────────────────────┘
````

Código

---

## 🔧 Tecnologias Utilizadas

| Componente     | Tecnologia        |
| -------------- | ----------------- |
| Frontend       | HTML, CSS, JS     |
| Servidor Web   | Python + Sockets  |
| API            | FastAPI           |
| Banco de Dados | PostgreSQL        |
| ORM            | SQLAlchemy        |
| Testes         | Pytest (futuro)   |
| Documentação   | Markdown (README) |

---

oni_web/
│
├── oni_api/ # Backend (FastAPI)
│ ├── app/
│ │ ├── database.py # Conexão PostgreSQL
│ │ ├── models/ # Modelos SQLAlchemy
│ │ ├── routers/ # Endpoints
│ │ ├── schemas/ # Pydantic
│ │ ├── main.py # EntryPoint da API
│ │ └── init.py
│ └── venv/
│ ├── templates/ # Páginas HTML
│ ├── index.html
│ ├── about.html
│ ├── lore.html
│ └── projects.html
│ ├── static/ # Arquivos estáticos
│ ├── css/ │ │ └── style.css
│ ├── js/ │ └── images/
│ ├── server.py # Servidor Web customizado
└── README.md # Documentação

```

```
