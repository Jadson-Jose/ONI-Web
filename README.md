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
