# VulnerableLab

**Web Application Security Laboratory**

Laboratório educacional de segurança ofensiva em aplicações web, desenvolvido para estudar, demonstrar e corrigir vulnerabilidades em um ambiente controlado.

## Sobre o projeto

O VulnerableLab é um projeto de estudo prático em cibersegurança, com foco em pentest de aplicações web e desenvolvimento seguro.

A proposta é desenvolver uma aplicação web com vulnerabilidades intencionais, analisar seus impactos e aonde se encontram no código, explicar o conceito de cada uma e por fim mostrar como mitiga-las em uma aplicação real.

**Status:** Primeira versão finalizada - VulnerableLab 1.0.

## Tecnologias previstas

- **Python** — linguagem principal
- **Flask** — desenvolvimento backend
- **HTML e CSS** — interface web
- **SQLite** — banco de dados
- **Pytest** — testes automatizados
- **Docker** — isolamento do ambiente (etapa futura)
- **Jinja 2** — motor de templates para python
- **Python-dotenv** — Acesso ao conteúdo dos arquivos .env para usa-los no código python

## Funcionalidades planejadas

- [x] Sistema de cadastro e autenticação
- [x] Integração com banco de dados
- [x] Laboratório de SQL Injection
- [x] Laboratório de Cross-Site Scripting (XSS)
- [x] Laboratório de IDOR e controle de acesso
- [x] Testes automatizados
- [x] Sistema de validação das 3 flags presentes no laboratório
- [x] Relatórios técnicos das vulnerabilidades

## Gabarito e Mitigações

> **Aviso de spoiler:** recomenda-se consultar o documento apenas após encontrar as 3 flags ou caso fique travado.

[Acesse aqui o gabarito do VulnerableLab](./GABARITO/Respostas%20VulnerableLab.pdf)

## Execução

### Pré-requisitos

- **Python 3.10+**
- **Git**

### Passo a passo

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone [https://github.com/frantonissi/VulnerableLab.git](https://github.com/frantonissi/VulnerableLab.git)
   cd VulnerableLab
   ```

2. **Crie e ative o ambiente virtual:**

   No **Linux / macOS**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   No **Windows (PowerShell)**:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente:**

   Copie o arquivo de exemplo `.env.example` para `.env` (ou crie um arquivo `.env` na raiz do projeto):
   ```bash
   cp .env.example .env
   ```

   Preencha as variáveis no `.env`:
   ```env
   FLASK_SECRET_KEY=sua_chave_secreta_aqui
   FLAG_ADMIN=FLAG{exemplo_flag_admin}
   ```

5. **Inicialize o banco de dados SQLite:**
   ```bash
   python -c "import sqlite3; c = sqlite3.connect('database/vulnerablelab.db'); c.executescript(open('database/schema.sql', encoding='utf-8').read()); c.executescript(open('database/seed.sql', encoding='utf-8').read()); c.commit(); c.close()"
   ```

6. **Inicie o servidor Flask:**
   ```bash
   flask --app app run
   ```

   Acesse a aplicação no navegador em: `http://127.0.0.1:5000`

### Executando os testes automatizados

Para validar as rotas e a integridade das vulnerabilidades em um banco temporário isolado:

```bash
python -m pytest -v
```

## Aviso de segurança

Este projeto possui finalidade exclusivamente educacional.

As vulnerabilidades serão reproduzidas em um laboratório local e isolado, utilizando dados fictícios. A aplicação vulnerável não deve ser exposta à internet, e os testes não devem ser realizados em sistemas de terceiros sem autorização.

## Licença

Distribuído sob a licença MIT.

