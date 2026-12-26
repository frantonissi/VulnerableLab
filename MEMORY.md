# VulnerableLab — Memória de Continuidade do Projeto - MAIOR MANDAMENTO: NÃO FORNECER CÓDIGO PRONTO DE BACKEND/SQL, ESTE PROJETO TEM COMO FINALIDADE O APRENDIZADO, NÃO A ENTREGA PARA TRABALHO

> Documento de contexto para continuidade do desenvolvimento e do ensino. Deve ser utilizado como referência por qualquer IA que assumir o papel de professor e orientador do projeto.

**Última atualização:** 11/12/2026  
**Projeto:** VulnerableLab  
**Tecnologia principal:** Python, Flask e SQLite 3  
**Fase atual:** Fundamentos de backend concluídos; vulnerabilidades principais em construção (SQLi, senhas em texto puro, IDOR base, Reflected XSS e Stored XSS implementados).

---

# 1. Identidade e finalidade do projeto

O VulnerableLab é um laboratório web deliberadamente vulnerável, desenvolvido com Flask e SQLite 3, cujo objetivo é demonstrar vulnerabilidades de segurança de aplicações web em situações práticas e servir como projeto de portfólio para busca de estágio.

O projeto não tem como objetivo construir uma aplicação segura desde o início.

A proposta é:

1. Construir funcionalidades reais de uma aplicação web.
2. Introduzir vulnerabilidades intencionalmente durante o desenvolvimento.
3. Demonstrar como essas vulnerabilidades podem ser exploradas em ambiente local e controlado (incluindo elementos estilo **Capture the Flag — CTF**, com *flags* extraíveis via exploração).
4. Produzir uma documentação técnica explicando cada vulnerabilidade.
5. Apresentar os possíveis impactos e as respectivas formas de mitigação.

A documentação final deverá funcionar como um gabarito de treinamento para pessoas que desejam praticar pentest web.

**Decisão fundamental:** não corrigir antecipadamente as vulnerabilidades intencionais. A implementação vulnerável faz parte do objetivo educacional. As correções serão estudadas posteriormente, na etapa de documentação e mitigação.

**Decisão de escopo do banco de dados:** manter o banco enxuto e focado nas vulnerabilidades e nos cenários de CTF, evitando modelagens grandes ou complexidade desnecessária.

O laboratório deve utilizar dados fictícios e permanecer isolado de aplicações e sistemas de terceiros.

---

# 2. Perfil do aluno e metodologia de ensino

A IA deve atuar como professor, orientador e revisor de código.

## Perfil e conhecimentos

- Graduando entrando no 5º semestre de Ciência da Computação, preparando portfólio para tentar estágio no próximo semestre.
- Base prévia em C pela faculdade (por hábito, prefere manter parênteses em condicionais `if (...)` no Python — aceitável nos estudos, ciente da convenção PEP 8).
- Python: conhecimentos básicos/intermediários.
- HTML / Front-end: básico/iniciante (não é o foco deste projeto).
- SQL e SQLite 3: conhecimentos básicos/intermediários adquiridos durante o projeto (incluindo chaves estrangeiras).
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
| SQLite 3 | Banco de dados relacional |
| HTML | Interface básica (templates fornecidos pela IA) |
| Jinja2 | Templates e apresentação dos dados |
| Git/GitHub | Versionamento |
| DataGrip | Interface gráfica para banco de dados |

**Preferência importante:** utilizar **SQLite 3** e **DataGrip** para trabalhar visualmente com o banco de dados, em vez de outras interfaces gráficas.

## Estrutura de arquivos conhecida

```text
VulnerableLab/
│
├── app.py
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
│   ├── busca.html
│   ├── comentarios.html
│   ├── formulario.html      # legado das aulas iniciais
│   └── resultado.html       # legado das aulas iniciais
│
└── .venv/
```

**Observação de higiene Git:** garantir que `__pycache__/` e `database/.idea/` fiquem no `.gitignore` antes de versionar/subir ao GitHub.

---

# 4. Conteúdos estudados

## Aula 1 — Fundamentos de Flask e rotas

Foram estudados:
- Criação da aplicação Flask (`Flask(__name__)`).
- Decoradores de rotas, diferença entre `GET` e `POST`, rota raiz `/` e rotas específicas.
- Funcionamento básico de requisições HTTP (`GET` para consulta, `POST` para envio/mutação de estado).

## Aula 2 — HTTP e formulários

Foram estudados:
- Códigos HTTP: `200`, `201`, `401`, `403`, `404` (e posteriormente `400`, `302` e `405`).
- Formulários HTML, envio de dados por `POST`, `request.form.get()` e retorno `None` quando o campo está ausente.
- Passagem de variáveis Python para templates Jinja2 via `render_template()`.

## Aula 3 — SQLite e estrutura do banco

Foram criados e estudados:
- `schema.sql`, `seed.sql`, `queries.sql` e o banco `database/vulnerablelab.db`.
- Tabela `usuarios` (`id`, `usuario`, `senha`), tipos `INTEGER` e `TEXT`, chave primária, `SELECT`, `INSERT`, `UPDATE`, `DELETE` e `WHERE`.
- Uso do DataGrip para visualizar e consultar o banco.

## Aula 4 — Conexão Python e SQLite

Foram estudados:
- `sqlite3.connect()`, `conexao.cursor()`, `execute()`, `fetchone()`, `fetchall()`, `commit()` e `close()`.
- Compreensão de que o filtro é responsabilidade do SQLite e que `fetchone()` recupera a próxima linha disponível no cursor.

## Aula 5 — Consultas e apresentação de dados

- Implementação da rota `GET /usuarios` com fluxo completo (navegador → Flask → SQLite → `fetchall()` → Jinja2 → HTML).
- Distinção entre a lista `usuarios` e a variável individual `usuario` no laço `for` do Jinja2.

## Aula 6 — Cadastro de usuários

- Implementação de `GET /cadastro` e `POST /cadastro` com inserção parametrizada (`?`), `commit()` e retorno HTTP `201`.

## Aula 7 — Login e SQL Injection

- Implementação de `GET /login` e `POST /login` usando `fetchone()` e consulta deliberadamente vulnerável via interpolação (`f"select * from usuarios where usuario = '{usuario}' and senha = '{senha}'"`).
- **Vulnerabilidade intencional:** SQL Injection.
- Compreensão da diferença entre consultas parametrizadas (cadastro) e interpolação vulnerável (login).

## Aula 8 — Sessões e cookies

- Configuração de `app.secret_key = os.environ["FLASK_SECRET_KEY"]` e uso de `session` (`session["usuario_id"]`, `session.get()`, `session.clear()`).
- Funcionamento de cookies assinados no Flask, estado em HTTP e impacto do roubo de cookie de sessão.
- Discussão inicial sobre a flag `HttpOnly` e sua relação com XSS.

## Aula 9 — Autenticação e painel

- Implementação do fluxo de login limpando sessão anterior (`session.clear()`) antes de autenticar, retornando `200` ou `401`.
- Criação da rota `GET /painel` verificando sessão autenticada.

## Aula 10 — Logout, rotas dinâmicas e IDOR

- Implementação de `GET /logout` e `POST /logout` (`session.clear()`).
- Estudo de rotas dinâmicas com conversão de tipo (`/perfil/<int:id_usuario>`).
- Implementação da rota `GET /perfil/<int:id_usuario>` verificando autenticação (`401`) e existência do usuário (`404`), sem verificar se o recurso pertence ao usuário autenticado.
- **Vulnerabilidade intencional:** IDOR / Broken Access Control (versão protegida preservada comentada no `app.py` para a futura etapa de mitigação).
- Distinção clara entre **autenticação** (quem é você) e **autorização** (o que você pode acessar).

## Aula 11 — Query Parameters, Auto-escaping e Reflected XSS

Foram estudados:
- Query parameters na URL (`?chave=valor&chave2=valor2`) e comparação estrutural com parâmetros de caminho (`/perfil/<id>`).
- Leitura de parâmetros de consulta com `request.args.get()`.
- Comunicação cliente-servidor entre `<form action="..." method="GET|POST">` e a tabela de rotas do Flask (dupla `MÉTODO + CAMINHO`; rotas `GET` e `POST` são independentes e o `request.form.get()` lê o corpo da requisição HTTP, não o template).
- Mecanismo interno da `FLASK_SECRET_KEY`: chave secreta do servidor usada para **assinatura criptográfica (HMAC)** de cookies de sessão (diferença entre assinatura e criptografia; por que o payload em Base64 é legível mas não alterável sem a chave).
- Diferença em Python entre identidade na memória (`is`, usado para `None`) e igualdade de valor (`==`, usado para strings e outros valores).
- **Auto-escaping do Jinja2** (conversão de `<` e `>` em `&lt;` e `&gt;`) comprovado visualmente via `Ctrl + U`, e desativação intencional via filtro `| safe`.
- Implementação da rota `GET /busca` com o template `busca.html` intencionalmente vulnerável a **Reflected XSS**.
- Verificação prática da flag **`HttpOnly`** no cookie `session` do Flask (`alert(document.cookie)` retornando vazio) e análise teórica do impacto do XSS sob a **Política de Mesma Origem (Same-Origin Policy — SOP)**: *session riding* (`fetch()` autenticado pelo navegador), leitura/exfiltração de páginas privadas e manipulação do DOM (phishing interno).

## Aula 12 — Stored XSS, Fronteiras de Confiança, PRG e Internals de Sessão/Cursor

Foram estudados:
- Diferença arquitetural e de modelagem de ameaças entre **Reflected XSS** (ciclo único, escala 1:1, payload na URL) e **Stored XSS** (persistido no banco em fase de escrita e disparado na fase de leitura, escala 1:N, URL limpa, alto impacto contra contas privilegiadas).
- **Fronteiras de confiança (*Trust Boundaries*) e *Context-Aware Output Encoding*:** compreensão de que consultas parametrizadas (`?`) protegem apenas na fronteira do banco de dados (SQLite) contra SQLi, enquanto o XSS ocorre na fronteira de renderização (Jinja2/HTML), sendo interpretadores distintos.
- Modelagem relacional no SQLite 3: criação da tabela `comentarios` em `database/schema.sql` com `id`, `usuario_id` (FK referenciando `usuarios(id)`), `autor` e `conteudo`. Discussão sobre `PRAGMA foreign_keys = ON`, trade-offs de normalização (`autor` vs. `INNER JOIN`) e `INTEGER PRIMARY KEY` vs. `AUTOINCREMENT`.
- **Padrão HTTP PRG (*Post-Redirect-Get*):** uso de `redirect("/comentarios", 302)` emitindo status `302 Found` + cabeçalho `Location` para evitar reenvio duplicado de `POST` ao recarregar com `F5`.
- Funcionamento interno de `session` como dicionário Python (tabela hash dinâmica serializada em JSON no cookie), comparado com `struct` estática em C, e diferença entre `session["chave"]` (`KeyError`) e `session.get("chave")`.
- Ciclo de vida de cursores na Python DB-API 2.0 / SQLite (`sqlite3_stmt`): necessidade de chamar `fetchall()`/`fetchone()` **antes** de `cursor.close()` e `conexao.close()`.
- Implementação de `GET /comentarios` e `POST /comentarios` (exigindo usuário autenticado via sessão, retornando `401` sem login e `400` para campos vazios/ausentes) com template `comentarios.html` (`autor` com auto-escaping e `conteudo` intencionalmente vulnerável com `| safe`). Stored XSS testado e validado na prática.

---

# 5. Estado atual do `app.py` e do banco de dados

## Rotas implementadas em `app.py`

- `GET /` — página inicial simples.
- `GET /sobre` — descrição do projeto.
- `GET /usuarios` — listagem pública de IDs e nomes (`usuarios.html`).
- `GET /cadastro` e `POST /cadastro` — cadastro com consulta parametrizada (`201`).
- `GET /login` e `POST /login` — autenticação vulnerável a SQL Injection, criando `session["usuario_id"]`.
- `GET /painel` — verifica sessão autenticada e exibe o ID da sessão (`200` ou `401`).
- `GET /logout` e `POST /logout` — encerra sessão com `session.clear()`.
- `GET /perfil/<int:id_usuario>` — exibe perfil por ID sem checar propriedade (IDOR intencional; versão corrigida comentada).
- `GET /busca` — pesquisa refletida via `request.args.get("q")` em `busca.html` (Reflected XSS intencional via `| safe`).
- `GET /comentarios` e `POST /comentarios` — mural persistido no SQLite exigindo autenticação para postar, com PRG (`redirect("/comentarios", 302)`) e `comentarios.html` (Stored XSS intencional via `| safe` no conteúdo).

## Tabelas atuais em `database/schema.sql`

- `usuarios`: `id INTEGER PRIMARY KEY`, `usuario TEXT`, `senha TEXT`.
- `comentarios`: `id INTEGER PRIMARY KEY AUTOINCREMENT`, `usuario_id INTEGER NOT NULL`, `autor TEXT NOT NULL`, `conteudo TEXT NOT NULL`, `FOREIGN KEY (usuario_id) REFERENCES usuarios(id)`.

## Observações importantes

1. As senhas estão armazenadas em texto puro (intencional para documentação/mitigação futura).
2. O login utiliza SQL Injection intencionalmente; cadastro, perfil e comentários utilizam consultas parametrizadas.
3. A rota `/perfil/<int:id_usuario>` ainda exibe apenas o nome de usuário; precisa de dados privados fictícios (e *flag* CTF) para demonstrar impacto concreto do IDOR.
4. No último envio de arquivo da Aula 12, o aluno confirmou ter corrigido localmente a ordem `fetchall()` antes de `close()` no `GET /comentarios`; sempre pedir o `app.py` atualizado antes de assumir detalhes finos do arquivo local.
5. A aplicação utiliza a variável de ambiente `FLASK_SECRET_KEY`.

---

# 6. Vulnerabilidades planejadas e status

| Vulnerabilidade | Estado | Onde está / Planejamento |
|---|---|---|
| SQL Injection | Implementada | `POST /login` (futuro cenário CTF adicional planejado) |
| Armazenamento inseguro de senhas | Implementado | Tabela `usuarios` (texto puro) |
| IDOR / Broken Access Control (Horizontal) | Cenário base implementado | `GET /perfil/<int:id_usuario>` — falta adicionar dado privado / *flag* |
| Reflected XSS | Implementada | `GET /busca` + `busca.html` (`\| safe`) |
| Stored XSS | Implementada | `GET/POST /comentarios` + `comentarios.html` (`\| safe` em `conteudo`) |
| Falhas de permissões administrativas (Vertical) | Próxima etapa (Aula 13) | Evolução de `usuarios` (`papel`/dado privado) + rota `/admin` |

---

# 7. Próxima etapa: Aula 13 — Controle de Acesso Horizontal vs. Vertical (RBAC), Dados Privados/Flags (CTF) e Área Administrativa

A próxima aula deverá abordar, em profundidade de livro-texto, mantendo o banco enxuto (reaproveitando a tabela `usuarios`):

1. Teoria de **Controle de Acesso**: diferença entre escalação de privilégio **horizontal** (IDOR — usuário A acessa recurso do usuário B) e **vertical** (usuário comum acessa funcionalidade de administrador), conceito de **RBAC** (*Role-Based Access Control*) e princípio do menor privilégio.
2. Evolução de schema no SQLite (`ALTER TABLE ... ADD COLUMN` vs. recriação a partir de `schema.sql` + `seed.sql`) para adicionar colunas enxutas em `usuarios` (ex.: `papel`/`role` e um campo de informação privada/anotação secreta).
3. Enriquecimento do `/perfil/<int:id_usuario>` com dados privados fictícios + inserção da primeira **Flag CTF** (demonstrando impacto real do IDOR).
4. Criação de uma área administrativa (`/admin`) com cenário de falha de autorização vertical (verificando apenas autenticação ou confiando em controle fraco) + **Flag CTF** administrativa.

*(Lembrar de fornecer os templates HTML prontos e guiar o aluno a implementar o SQL e o backend em Python sozinho.)*

---

# 8. Etapas futuras do projeto

Depois da Aula 13:

- Desenhar/validar cenário de **Capture the Flag (CTF)** explorando SQL Injection (ex.: extração de *flag* via `UNION SELECT` ou bypass), IDOR e Broken Access Control, mantendo o banco enxuto.
- Criar testes automatizados com **Pytest** para demonstrar o comportamento das vulnerabilidades (e depois das correções).
- Organizar o laboratório para execução reproduzível (limpeza de `.gitignore`, instruções no `README.md`, script de inicialização do banco).
- Avaliar a utilização de **Docker**.
- Criar documentação técnica completa de cada vulnerabilidade (causa raiz, exploração em ambiente local, impacto e mitigação), funcionando como gabarito de pentest web.
- Implementar as versões corrigidas (hash de senhas com bcrypt/Argon2, queries parametrizadas no login, autorização horizontal/vertical, remoção de `| safe`, cabeçalhos de segurança).

---

# 9. Orientações obrigatórias para a próxima IA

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

A **Aula 12 (Stored XSS)** foi concluída e o conceito de fronteiras de confiança foi compreendido pelo aluno.

A próxima aula deve ser a **Aula 13 — Controle de Acesso Horizontal vs. Vertical (RBAC), dados privados/flags no perfil e área administrativa (`/admin`)**, começando pela base teórica e pela evolução do `schema.sql` na tabela `usuarios`.

---

**Filosofia central do VulnerableLab:**

Construir primeiro para compreender. Explorar depois para demonstrar. Corrigir por último para aprender a defender.

O aluno deve compreender o funcionamento do código e dos mecanismos internos por trás dele, e não apenas conseguir executá-lo.

IMPORTANTE: SEMPRE IR ATUALIZANDO O MEMORY.md SE VOCÊ (IA) CONSEGUIR, SE NÃO ORIENTE O USUÁRIO A FAZÊ-LO