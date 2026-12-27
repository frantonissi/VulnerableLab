# VulnerableLab — Memória de Continuidade do Projeto - MAIOR MANDAMENTO: NÃO FORNECER CÓDIGO PRONTO DE BACKEND/SQL, ESTE PROJETO TEM COMO FINALIDADE O APRENDIZADO, NÃO A ENTREGA PARA TRABALHO

> Documento de contexto para continuidade do desenvolvimento e do ensino. Deve ser utilizado como referência por qualquer IA que assumir o papel de professor e orientador do projeto.

**Última atualização:** 26/12/2026  
**Projeto:** VulnerableLab  
**Tecnologia principal:** Python, Flask e SQLite 3  
**Fase atual:** Todas as 6 vulnerabilidades base + cenário CTF de SQLi `UNION SELECT` (Flags 1, 2 e 3) implementados e validados em ambiente local. Próxima fase: Testes Automatizados com Pytest, seguido de Documentação Técnica & Mitigações.

---

# 1. Identidade e finalidade do projeto

O VulnerableLab é um laboratório web deliberadamente vulnerável, desenvolvido com Flask e SQLite 3, cujo objetivo é demonstrar vulnerabilidades de segurança de aplicações web em situações práticas e servir como projeto de portfólio para busca de estágio.

O projeto não tem como objetivo construir uma aplicação segura desde o início.

A proposta é:

1. Construir funcionalidades reais de uma aplicação web.
2. Introduzir vulnerabilidades intencionalmente durante o desenvolvimento.
3. Demonstrar como essas vulnerabilidades podem ser exploradas em ambiente local e controlado (incluindo elementos estilo **Capture the Flag — CTF**, com *flags* extraíveis via exploração).
4. Comprovar o comportamento das vulnerabilidades (e depois das correções) com **testes automatizados em Pytest**.
5. Produzir uma documentação técnica explicando cada vulnerabilidade, seus impactos e suas mitigações.

A documentação final deverá funcionar como um gabarito de treinamento para pessoas que desejam praticar pentest web.

**Decisão fundamental:** não corrigir antecipadamente as vulnerabilidades intencionais. A implementação vulnerável faz parte do objetivo educacional. As correções serão aplicadas na etapa de documentação e mitigação (versões corrigidas de `/perfil` e `/admin` ficam preservadas comentadas no `app.py` para referência).

**Decisão de escopo do banco de dados:** manter o banco enxuto e focado nas vulnerabilidades e nos cenários de CTF, evitando modelagens grandes ou complexidade desnecessária.

O laboratório deve utilizar dados fictícios e permanecer isolado de aplicações e sistemas de terceiros.

---

# 2. Perfil do aluno e metodologia de ensino

A IA deve atuar como professor, orientador e revisor de código.

## Perfil e conhecimentos

- Graduando entrando no 5º semestre de Ciência da Computação, preparando portfólio para tentar estágio no próximo semestre.
- Base prévia em C pela faculdade (por hábito, prefere manter parênteses em condicionais `if (...)` no Python — aceitável nos estudos, ciente da convenção PEP 8).
- Python: conhecimentos básicos/intermediários (prioridade atual é dominar o funcionamento real e a lógica de backend; refatoração estética/"código limpo" fica para etapa posterior).
- HTML / Front-end: básico/iniciante (não é o foco deste projeto).
- SQL e SQLite 3: conhecimentos intermediários adquiridos durante o projeto (DDL, DML, chaves estrangeiras, `DEFAULT`, `COUNT(*)`, `LIKE`, `UNION SELECT`, `sqlite_master`).
- Cibersegurança: maior familiaridade com conceitos de ataque do que com desenvolvimento e infraestrutura.
- Flask: aprendizado realizado durante o próprio desenvolvimento do projeto.

## Preferências de aprendizagem (OBRIGATÓRIO SEGUIR)

- **Profundidade de livro-texto (nível graduação em Ciência da Computação):** evitar explicações superficiais ou "resumo mastigado". Explicar mecanismos internos (protocolo HTTP, ciclo de requisição/roteamento no Flask, modelo de segurança do navegador/DOM/SOP, internals do SQLite/DB-API, estruturas de dados, comparações com C quando úteis), terminologia técnica formal e trade-offs de engenharia.
- **Templates HTML prontos:** o foco do projeto é **backend (Python/Flask), banco de dados e segurança web**. Sempre fornecer os templates HTML prontos quando necessários, explicando apenas os pontos que fazem interface/contrato com o backend.
- **Autonomia no backend e SQL:** não entregar código pronto de Python/Flask ou SQL quando o objetivo for exercício; propor exercícios progressivos, dar direcionamentos e revisar o código escrito pelo aluno.
- Ensinar progressivamente, sem pular fundamentos, relacionando conceitos novos aos já estudados.
- Retomar o conteúdo anterior quando houver uma pausa prolongada.
- Não presumir que uma funcionalidade funciona apenas porque o código parece correto. Diferenciar revisão estática de teste efetivamente executado (e lembrar que qualquer edição invalida o teste anterior).

---

# 3. Tecnologias e ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Flask | Framework web |
| python-dotenv | Carregamento local de variáveis de ambiente via `.env` |
| SQLite 3 | Banco de dados relacional |
| HTML | Interface básica (templates fornecidos pela IA) |
| Jinja2 | Templates e apresentação dos dados |
| Pytest | Testes automatizados (a partir da Aula 15) |
| Git/GitHub | Versionamento |
| DataGrip | Interface gráfica para banco de dados |

**Preferência importante:** utilizar **SQLite 3** e **DataGrip** para trabalhar visualmente com o banco de dados, em vez de outras interfaces gráficas.

## Estrutura de arquivos conhecida

```text
VulnerableLab/
│
├── app.py
├── .env                     # segredos locais (NUNCA subir ao GitHub)
├── .env.example             # modelo de variáveis sem valores reais
├── .gitignore               # ignorar .env, .venv/, __pycache__/, .idea/
├── LICENSE
├── MEMORY.md
├── README.md
├── requirements.txt
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   ├── queries.sql
│   └── vulnerablelab.db
│
├── templates/
│   ├── usuarios.html
│   ├── cadastro.html
│   ├── login.html
│   ├── logout.html
│   ├── perfil.html
│   ├── admin.html
│   ├── busca.html
│   ├── buscar_usuarios.html
│   ├── comentarios.html
│   ├── formulario.html      # legado das aulas iniciais
│   └── resultado.html       # legado das aulas iniciais
│
└── .venv/
```

---

# 4. Conteúdos estudados

## Aula 1 — Fundamentos de Flask e rotas
- Criação da aplicação Flask (`Flask(__name__)`), decoradores de rotas, diferença entre `GET` e `POST` e roteamento pela dupla `(MÉTODO + CAMINHO)`.

## Aula 2 — HTTP e formulários
- Códigos HTTP (`200`, `201`, `302`, `400`, `401`, `403`, `404`, `405`), formulários HTML, envio por `POST`, `request.form.get()` (diferença entre `None`, `""` e `" "`) e `render_template()`.

## Aula 3 — SQLite e estrutura do banco
- Separação entre `schema.sql`, `seed.sql` e `queries.sql`; idempotência com `CREATE TABLE IF NOT EXISTS`; tipos `INTEGER`/`TEXT`, chave primária e operações CRUD; inspeção visual no DataGrip.

## Aula 4 — Conexão Python e SQLite
- Python DB-API 2.0: `sqlite3.connect()`, `cursor()`, `execute()`, `fetchone()`, `fetchall()`, `commit()` e `close()`.

## Aula 5 — Consultas e apresentação de dados
- Implementação de `GET /usuarios` com fluxo completo (navegador → Flask → SQLite → Jinja2 → HTML).

## Aula 6 — Cadastro de usuários
- Implementação de `GET /cadastro` e `POST /cadastro` com consulta parametrizada (`?`), `commit()` e status `201`.

## Aula 7 — Login e SQL Injection
- Implementação de `GET /login` e `POST /login` com consulta deliberadamente vulnerável via f-string (`SQL Injection` — auth bypass).

## Aula 8 — Sessões e cookies
- Configuração da `FLASK_SECRET_KEY` para assinatura criptográfica simétrica (**HMAC** — chave única no servidor; integridade vs. criptografia), uso de `session` e discussão da flag `HttpOnly`.

## Aula 9 — Autenticação e painel
- Limpeza preventiva de sessão (`session.clear()`) antes de autenticar no `POST /login` e criação da rota `GET /painel`.

## Aula 10 — Logout, rotas dinâmicas e IDOR
- Implementação de `GET/POST /logout` e rota dinâmica `GET /perfil/<int:id_usuario>` vulnerável a IDOR (distinção entre autenticação `401` e autorização `403`).

## Aula 11 — Query Parameters, Auto-escaping e Reflected XSS
- `request.args.get()`, auto-escaping do Jinja2 (`<` → `&lt;`), desativação intencional via `| safe` em `GET /busca` (`busca.html`), validação prática de `HttpOnly` (`alert(document.cookie)` vazio) e impacto sob a *Same-Origin Policy* (SOP): *session riding*, leitura/exfiltração e manipulação do DOM.

## Aula 12 — Stored XSS, Fronteiras de Confiança, PRG e Internals de Sessão/Cursor
- Reflected XSS (1:1) vs. Stored XSS (persistido, 1:N, URL limpa), *Trust Boundaries* e *Context-Aware Output Encoding* (parâmetro SQL não substitui escape HTML).
- Criação da tabela `comentarios` com `FOREIGN KEY (usuario_id) REFERENCES usuarios(id)`, `PRAGMA foreign_keys`, `INTEGER PRIMARY KEY` vs. `AUTOINCREMENT`.
- Padrão HTTP **PRG (Post-Redirect-Get)** com `redirect("/comentarios", 302)` + cabeçalho `Location`.
- Internals de `session` (tabela hash dinâmica serializada em JSON vs. `struct` em C) e ciclo de vida de cursores (`fetchall()` antes de `close()`).
- Implementação de `GET/POST /comentarios` com `comentarios.html` (`autor` escapado e `conteudo` vulnerável com `| safe`).

## Aula 13 — Controle de Acesso (RBAC), Evolução de Schema, Variáveis de Ambiente (`.env`) e Área Administrativa (`/admin`)
- **OWASP A01 — Broken Access Control:** Escalação de Privilégio Horizontal (IDOR) vs. Vertical (falta de *role check*), modelo **RBAC**, Princípio do Menor Privilégio, *Deny by Default* e rejeição à Segurança por Obscuridade.
- Evolução de `usuarios` com `papel TEXT NOT NULL DEFAULT 'comum'` e `nota_privada TEXT`; `ALTER TABLE` vs. recriação; relação entre nome de FK (`usuario_id`) e PK (`usuarios(id)`).
- Amplificação de `/perfil/<int:id_usuario>` (`perfil.html`) expondo **Flag 1** (`FLAG{221220261301}`).
- Agregação `COUNT(*)`, implementação de `GET /admin` (`admin.html`, vulnerável a escalação vertical + **Flag 2**) e estudo prático/comparativo das mitigações `/adminCorrigidoSessao` (risco de *stale session*) vs. `/adminCorrigidoBD` (*Source of Truth* + `try ... finally`).
- Gestão de segredos com `.env`, `.env.example`, `.gitignore` e `python-dotenv` (`load_dotenv()`, `os.environ` vs. `os.getenv`).

## Aula 14 — Desafio CTF de SQL Injection (`UNION SELECT`, `sqlite_master` e Flag 3)

Foram estudados:
- **Taxonomia de SQL Injection:** Auth Bypass (predicado booleano em `/login`), In-band UNION-based, In-band Error-based e Blind (Boolean / Time-based).
- **Operador `LIKE` e curingas (`%`, `_`):** diferença entre igualdade exata (`=`) e casamento de padrão (`LIKE '%termo%'`); análise léxica de como a interpolação em f-string permite escapar do literal com `'` e comentar o sufixo `%'` com `--`.
- **Álgebra relacional e regras do `UNION` no SQLite:** exigência de mesma aridade (número de colunas — testada na prática forçando erro com 3 colunas), *Type Affinity* (tipagem dinâmica do SQLite) e `UNION` vs. `UNION ALL`.
- **Introspecção de metadados:** leitura do catálogo `sqlite_master` (`name`, `sql` onde `type = 'table'`) para descobrir tabelas e colunas ocultas sem acesso ao `schema.sql`.
- Criação da tabela oculta `segredos` (`id`, `nome`, `valor`) contendo a **Flag 3** (nunca referenciada no `app.py`).
- Implementação de `GET /buscar-usuarios` (`buscar_usuarios.html`, sem `| safe`) com abertura de `conexao`/`cursor` antes do `try ... finally` e query vulnerável `SELECT id, usuario FROM usuarios WHERE usuario LIKE '%{termo}%'`.
- Exploração completa validada na prática (`'UNION select id, valor from segredos --`) e compreensão da fronteira de execução entre o motor SQLite (onde vivem Flags 1 e 3) e as variáveis de ambiente do processo Python (`.env`, onde vive `FLAG_ADMIN`, inacessível via SQLi).

---

# 5. Estado atual do `app.py` e do banco de dados

## Rotas ativas em `app.py`

- `GET /` — página inicial simples.
- `GET /sobre` — descrição do projeto.
- `GET /usuarios` — listagem pública de IDs e nomes (`usuarios.html`).
- `GET /cadastro` e `POST /cadastro` — cadastro com consulta parametrizada (`201`); `papel` preenchido automaticamente com `'comum'` pelo `DEFAULT`.
- `GET /login` e `POST /login` — autenticação vulnerável a SQL Injection (auth bypass), gravando `session["usuario_id"]` e `session["papel_usuario"]`.
- `GET /painel` — verifica sessão autenticada (`200` ou `401`).
- `GET /logout` e `POST /logout` — encerra sessão com `session.clear()`.
- `GET /perfil/<int:id_usuario>` — exibe `id`, `usuario`, `papel` e `nota_privada` em `perfil.html` sem checar propriedade (IDOR horizontal ativo + **Flag 1**; versão corrigida comentada).
- `GET /busca` — pesquisa refletida via `request.args.get("q")` em `busca.html` (Reflected XSS ativo via `| safe`).
- `GET /buscar-usuarios` — busca parcial com `LIKE` em `buscar_usuarios.html` sem `| safe` (SQL Injection UNION-based ativo → extrai **Flag 3** da tabela oculta `segredos`).
- `GET /comentarios` e `POST /comentarios` — mural persistido no SQLite exigindo autenticação para postar, com PRG (`redirect("/comentarios", 302)`) e `comentarios.html` (Stored XSS ativo via `| safe` em `conteudo`).
- `GET /admin` — painel administrativo em `admin.html` exibindo total de comentários (`COUNT(*)`), lista `id, usuario, papel` e `FLAG_ADMIN` (vinda do `.env`), exigindo apenas autenticação (`401`) sem checar papel (Escalação Vertical ativa + **Flag 2**; `/adminCorrigidoSessao` e `/adminCorrigidoBD` preservadas comentadas).

## Tabelas atuais em `database/schema.sql`

- `usuarios`: `id INTEGER PRIMARY KEY`, `usuario TEXT`, `papel TEXT NOT NULL DEFAULT 'comum'`, `senha TEXT`, `nota_privada TEXT`.
- `comentarios`: `id INTEGER PRIMARY KEY AUTOINCREMENT`, `usuario_id INTEGER NOT NULL`, `autor TEXT NOT NULL`, `conteudo TEXT NOT NULL`, `FOREIGN KEY (usuario_id) REFERENCES usuarios(id)`.
- `segredos`: `id INTEGER PRIMARY KEY`, `nome TEXT NOT NULL`, `valor TEXT NOT NULL` (tabela oculta de CTF com a Flag 3).

## Variáveis de ambiente (`.env`)

- `FLASK_SECRET_KEY` — chave de assinatura HMAC das sessões do Flask.
- `FLAG_ADMIN` — Flag 2 exibida no painel `/admin`.

---

# 6. Vulnerabilidades e status

| Vulnerabilidade | Estado | Onde está |
|---|---|---|
| SQL Injection (Auth Bypass) | Implementada | `POST /login` |
| SQL Injection (UNION-based CTF) | Implementada + Flag 3 | `GET /buscar-usuarios` + `buscar_usuarios.html` → tabela oculta `segredos` |
| Armazenamento inseguro de senhas | Implementado | Tabela `usuarios` (texto puro) |
| IDOR / Broken Access Control (Horizontal) | Implementada + Flag 1 | `GET /perfil/<int:id_usuario>` + `perfil.html` |
| Reflected XSS | Implementada | `GET /busca` + `busca.html` (`\| safe`) |
| Stored XSS | Implementada | `GET/POST /comentarios` + `comentarios.html` (`\| safe` em `conteudo`) |
| Falhas de permissões administrativas (Vertical) | Implementada + Flag 2 | `GET /admin` + `admin.html` (versões corrigidas comentadas) |

---

# 7. Próxima etapa definida pelo aluno (Ordem: 1 ✔ → 2 → 3)

1. ~~Desafio CTF de SQL Injection (`UNION SELECT` + Flag 3)~~ — **Concluído na Aula 14.**
2. **Próxima aula — Aula 15: Testes Automatizados com Pytest:**
   - Teoria de testes de integração/segurança em backend web (`app.test_client()` do Flask rodando requisições HTTP em memória sem subir servidor).
   - **Isolamento de ambiente de teste:** como parametrizar o caminho do banco de dados no `app.py` (ex.: `app.config["DATABASE"]`) para que o Pytest use um SQLite temporário (`tmp_path`) inicializado a partir de `schema.sql` + `seed.sql` sem sujar `database/vulnerablelab.db`.
   - Escrita de testes automatizados comprovando fluxos legítimos e a exploração das vulnerabilidades (SQLi Auth Bypass, SQLi `UNION SELECT` capturando Flag 3, IDOR capturando Flag 1, Escalação Vertical capturando Flag 2, Reflected XSS e Stored XSS).
3. **Etapa seguinte — Documentação Técnica & Mitigações (e extras opcionais):**
   - Gabarito técnico completo de pentest (causa raiz, PoC, impacto, mitigação).
   - Mitigações reais (hash de senhas com bcrypt/Argon2, queries parametrizadas, RBAC/ownership checks, remoção de `| safe`, cabeçalhos de segurança).
   - Ideia futura anotada pelo aluno: rota de login administrativa protegida contra SQLi mas sem *rate limiting* (OWASP A07 — Força Bruta com `ffuf`/`hydra`).
   - Reprodutibilidade e avaliação de Docker.

---

# 8. Orientações obrigatórias para a próxima IA

A IA que assumir o projeto deve:

1. Ler este documento antes de continuar.
2. Atuar como professor em nível de livro-texto de Ciência da Computação, não como gerador raso de código.
3. Fornecer os **templates HTML prontos** (explicando os pontos de integração), mas **NÃO fornecer código pronto de backend Python/Flask nem SQL** nos exercícios.
4. Não reiniciar as aulas já concluídas sem necessidade.
5. Solicitar o `app.py` (ou `schema.sql`) atualizado quando precisar revisar o código local real.
6. Diferenciar erros de sintaxe, erros de lógica, trade-offs de design e vulnerabilidades intencionais.
7. Não corrigir vulnerabilidades intencionais do laboratório antes da etapa de mitigação.
8. Manter o banco de dados enxuto conforme preferência do aluno.
9. Sempre orientar ou fornecer a atualização do `MEMORY.md` ao encerrar cada aula.

**Ponto de retomada oficial:**

A **Aula 14 (Desafio CTF de SQL Injection `UNION SELECT` + Flag 3)** foi concluída e validada na prática.

A próxima aula é a **Aula 15 — Testes Automatizados com Pytest**, começando pela teoria de testes em Flask (`app.test_client()`), isolamento de banco de dados de teste via `app.config` + `tmp_path` e fixtures do Pytest.

---

**Filosofia central do VulnerableLab:**

Construir primeiro para compreender. Explorar depois para demonstrar. Corrigir por último para aprender a defender.

O aluno deve compreender o funcionamento do código e dos mecanismos internos por trás dele, e não apenas conseguir executá-lo.

IMPORTANTE: SEMPRE IR ATUALIZANDO O MEMORY.md SE VOCÊ (IA) CONSEGUIR, SE NÃO ORIENTE O USUÁRIO A FAZÊ-LO