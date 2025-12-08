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

## 🛰️ Visão Geral do Projeto

O **ONI Web** é uma plataforma completa baseada no universo de _Halo_, parte do projeto maior da **ONI (Office of Naval Intelligence)**.

O sistema possui:

- Servidor web próprio (Python + sockets)
- Sistema de arquivos estáticos (CSS, JS, imagens)
- Templates HTML
- API robusta em FastAPI
- Banco de dados PostgreSQL

**Futuro:** sistema de busca, páginas dinâmicas, painel administrativo e recursos da lore completa de Halo.

---

## 🧩 Arquitetura de Diretórios

```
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

---

## ⚙️ Backend (API ONI)

Estrutura modular:

- **Models**
- **Schemas**
- **Routers**
- **Database**

---

## 🗄️ Banco de Dados

```sql
CREATE USER oni_user WITH PASSWORD '285903';
CREATE DATABASE oni_web OWNER oni_user;
GRANT ALL PRIVILEGES ON DATABASE oni_web TO oni_user;
```

---

DATABASE_URL = "postgresql://oni_user:285903@localhost:5432/oni_web"

---

🧱 Modelos Criados
Entidades principais:

- **Faction**
- **Species**
- **Character**
- **Planet**
- **Event**

---

class Faction(Base):
**tablename** = "factions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

---

## 🌐 Servidor Web Customizado (Sockets)

Trecho principal:

if route.startswith("/static/"):
real_path = route.lstrip("/")
content, mime_type = load_static(real_path)

---

## 🎨 Sistema de Arquivos Estáticos

- **CSS inicial**
- **Sistema MIME**
- **Suporte para imagens, JS, ícones**

---

## 🧩 Primeiras Rotas HTML

- **/ — Home**
- **/about — Sobre a ONI**
- **/lore — Lore Halo**
- **/projects — Projetos da ONI**

---

## 🧭 Roadmap

### 1. Banco e Models

- **Criar DB**
- **Criar usuário**
- **Criar Models**
- **Criar relações**

### 2. Popular dados iniciais

- **API com FastAPI**
- **Endpoints CRUD**
- **Documentação automática**
- **Sistema de busca**
- **HTML Dinâmico**
- **Consumir API no frontend**
- **Páginas dinâmicas**
- **Painel Administrativo**
- **CRUD para lore**
- **Gerenciar conteúdo**
- **Docker**
- **Dockerizar API + DB + Web server**

---

## 🚀 Como Rodar o Projeto

## 1. Ativar virtualenv

cd oni_api
source venv/bin/activate

## 2. Rodar API

uvicorn app.main:app --reload

## 3. Rodar servidor web

python3 server.py
