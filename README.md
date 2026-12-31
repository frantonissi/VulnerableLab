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

## Documentação

Cada vulnerabilidade estudada será documentada com sua causa, demonstração em ambiente autorizado e respectiva correção.

O projeto utilizará referências da OWASP para orientar os estudos de segurança web.

## Execução

Dentro da pasta do projeto executar: 

## Aviso de segurança

Este projeto possui finalidade exclusivamente educacional.

As vulnerabilidades serão reproduzidas em um laboratório local e isolado, utilizando dados fictícios. A aplicação vulnerável não deve ser exposta à internet, e os testes não devem ser realizados em sistemas de terceiros sem autorização.

## Licença

Distribuído sob a licença MIT.

