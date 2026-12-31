from flask import Flask, render_template, request #importa a classe Flask que vai ser usada para implementar o servidor web
import sqlite3
from flask import session;
import os
import re
from flask import redirect

from dotenv import load_dotenv
load_dotenv()




app = Flask(__name__)  #- Flask(__name__) cria a aplicação usando o nome do módulo Python atual como referência.
                       #Cria a instância da aplicação. O __name__ informa ao Flask o nome do módulo Python atual, 
                       #ajudando o framework a localizar recursos da aplicação.
app.secret_key = os.getenv("FLASK_SECRET_KEY")
FLAG_ADMIN = os.getenv("FLAG_ADMIN")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.config["DATABASE"] = os.path.join(BASE_DIR, "database", "vulnerablelab.db")

@app.get("/") #É um decorador que associa a rota / a uma função que responde a requisições HTTP do tipo GET. (basicamente, se procurar apenas o diretorio /, ele retorna a funcao inicio)
def inicio(): #Função do python que vai ser executada quando alguem acessar essa rota
    return render_template("inicio.html"), 200

@app.get("/sobre") #decorador que associa a rota /sobre
def sobre():
    return render_template("sobre.html"), 200
    #O Flask permite retornar  dois valores, o corpo da resposta em HTML e o código de status HTTP (200, 201, etc)
    #mas tem que ver se faz sentido, pq por exemplo, o 201 que indica que deu certo e algo foi construido, deve
    #ser usado principalmente com POST, GET serve para consultar recursos, nao crialos


#@app.get("/formulario") #adiciona o diretorio com o decorador
#def mostrar_formulario():
#    return render_template("formulario.html") #o render_template serve para fazer o flask procurar dentro da pasta template os arquivos .html


    
#@app.post("/formulario")
#def receber_informacao():
#    nome = request.form.get("nome")
#    return render_template("resultado.html", nome = nome) #O primeiro nome define o nome pelo qual o HTML conhecerá a variável. o segundo nome representa a variável Python que contém o valor recebido.


#@app.get("/usuarios")
#def mostrar_usuarios():
 #   conexao = conectar_banco() #cria uma conexão com o banco de dados
 #   cursor = conexao.cursor() #objeto que usamos para executar comandos SQL e recuperar seus resultados, ele meio que vai indo 1 por 1 nas linhas 
#
  #  cursor.execute("SELECT id, usuario FROM usuarios ORDER BY id")
  #  usuarios = cursor.fetchall()
  #  cursor.close()
 #   conexao.close() 
 #   return render_template("usuarios.html", usuarios = usuarios) #passa o nome da variavel lá do html, como ta com for varrendo a variavel usuarios, passa usuarios
    

@app.get("/cadastro")
def mostrar_cadastro():
    return render_template("cadastro.html")

@app.post("/cadastro")
def processar_cadastro():
    
    usuario = (request.form.get("usuario") or "").strip() #pega a informação que foi enviada pelo metodo post
    senha = request.form.get("senha") or ""
    if (usuario == "" or senha == ""):
        return render_template("cadastro.html", erro = "Preencha usuário e senha para concluir o cadastro."), 400
    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT id FROM usuarios WHERE LOWER(usuario) = LOWER(?)", (usuario,))
        if (cursor.fetchone() is not None):
            return render_template("cadastro.html", erro = "Esse nome de usuário já está em uso. Escolha outro."), 409
        cursor.execute("insert into usuarios(usuario, senha) values(?, ?)", (usuario, senha))
        conexao.commit()    
    finally:
        cursor.close()
        conexao.close()
    

    return render_template("cadastro_sucesso.html", usuario = usuario), 201


@app.get("/login")
def mostrar_login():
    return render_template("login.html")


@app.post("/login")
def processar_login():
    flags_salvas = session.get("flags_capturadas", [])
    session.clear()
    if (flags_salvas):
        session["flags_capturadas"] = flags_salvas
    usuario = request.form.get("usuario")
    senha = request.form.get("senha")    
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(f"select * from usuarios where usuario = '{usuario}' and senha = '{senha}'")
    #cursor.execute("select * from usuarios where usuario = ? and senha = ?", (usuario, senha))
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if (resultado is not  None):
        session["usuario_id"] = resultado[0]
        session["usuario_nome"] = resultado[1]
        #
        # session:
        #   usuario_id = "papel definido no bd" // Funciona como um dicionario, aí a "palavra" usuario_id esta recebendo o "signficado" 1
        #
        #
        #
        session["papel_usuario"] = resultado[2]
        return render_template(
            "mensagem.html",
            codigo = 200,
            tipo = "sucesso",
            badge = "Sessão iniciada",
            titulo = "Login efetuado com sucesso",
            mensagem = f"Bem-vindo, {resultado[1]}! Sua sessão foi autenticada (ID #{resultado[0]}).",
            acoes = [
                {"texto": f"Acessar Meu Perfil (/perfil/{resultado[0]})", "url": f"/perfil/{resultado[0]}", "primario": True},
                {"texto": "Validar Flags", "url": "/flags", "primario": False},
                {"texto": "Ir para o Início", "url": "/", "primario": False},
            ]
        ), 200

    else:
        return render_template("login.html", erro = "Login inválido. Verifique usuário e senha."), 401
    

@app.get("/painel")
def existe_id():
    id_identificacao = session.get("usuario_id")
    if(id_identificacao is not None):
        return render_template(
            "mensagem.html",
            codigo = 200,
            tipo = "sucesso",
            badge = "Autenticado",
            titulo = "Sessão autenticada ativa",
            mensagem = f"Existe sessão autenticada para o usuário ID #{id_identificacao}.",
            acoes = [
                {"texto": f"Meu Perfil (/perfil/{id_identificacao})", "url": f"/perfil/{id_identificacao}", "primario": True},
                {"texto": "Validar Flags", "url": "/flags", "primario": False},
                {"texto": "Logout", "url": "/logout", "primario": False},
            ]
        ), 200
    else:
        return render_template(
            "mensagem.html",
            codigo = 401,
            tipo = "erro",
            badge = "Não autenticado",
            titulo = "Nenhuma sessão ativa",
            mensagem = "Não existe sessão autenticada no momento.",
            acoes = [
                {"texto": "Fazer Login", "url": "/login", "primario": True},
                {"texto": "Criar Conta", "url": "/cadastro", "primario": False},
            ]
        ), 401

@app.get("/logout")
def mostrar_logout():
    return render_template("logout.html")

@app.post("/logout")
def limpar_sessao():
    flags_salvas = session.get("flags_capturadas", [])
    session.clear()
    if (flags_salvas):
        session["flags_capturadas"] = flags_salvas
    return render_template(
        "mensagem.html",
        codigo = 200,
        tipo = "sucesso",
        badge = "Sessão encerrada",
        titulo = "Você fez logout!",
        mensagem = "Sua sessão foi encerrada com segurança.",
        acoes = [
            {"texto": "Entrar novamente", "url": "/login", "primario": True},
            {"texto": "Voltar ao Início", "url": "/", "primario": False},
        ]
    ), 200

"""
@app.get("/perfil/<int:id_usuario>")
def perfis(id_usuario):
    if(session.get("usuario_id") == id_usuario):
        return f"Bem vindo usuario : {id_usuario}", 200
    else:
        return "Voce tem autenticacao, mas nao tem autorizacao", 403
"""

@app.get("/perfil/<int:id_usuario>")    
def perfis(id_usuario):
    if(session.get("usuario_id") is None):
        return render_template(
            "mensagem.html",
            codigo = 401,
            tipo = "erro",
            badge = "Autenticação necessária",
            titulo = "Você não tem autenticação",
            mensagem = "Faça login antes de tentar acessar um perfil de usuário.",
            acoes = [
                {"texto": "Fazer Login", "url": "/login", "primario": True},
                {"texto": "Criar Conta", "url": "/cadastro", "primario": False},
            ]
        ), 401
    if(id_usuario == 1):
        if(session.get("papel_usuario") != "admin"):
            return render_template(
                "mensagem.html",
                codigo = 403,
                tipo = "erro",
                badge = "Acesso negado",
                titulo = "Acesso não autorizado",
                mensagem = "Você não tem autorização para acessar esse perfil.",
                acoes = [
                    {"texto": "Voltar ao Início", "url": "/", "primario": True},
                    {"texto": "Meu Perfil", "url": f"/perfil/{session.get('usuario_id')}", "primario": False},
                ]
            ), 403
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, usuario, papel, nota_privada FROM usuarios WHERE id = ?", (id_usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if(resultado is None):
        return render_template(
            "mensagem.html",
            codigo = 404,
            tipo = "aviso",
            badge = "Não encontrado",
            titulo = "Perfil não encontrado",
            mensagem = f"Não existe usuário cadastrado com o ID #{id_usuario}.",
            acoes = [
                {"texto": "Voltar ao Início", "url": "/", "primario": True},
            ]
        ), 404
    return render_template ("perfil.html", perfil = resultado)



@app.get("/busca")
def busca():
    termo = request.args.get("q")
    return render_template("busca.html", termo = termo)



@app.get("/comentarios")
def pagina_comentarios():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, autor, conteudo FROM comentarios ORDER BY id")
    comentario = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template("comentarios.html", comentarios = comentario)

@app.post("/comentarios")
def adicionar_comentarios():
    if(session.get("usuario_id") is None):
        return render_template(
            "mensagem.html",
            codigo = 401,
            tipo = "erro",
            badge = "Autenticação necessária",
            titulo = "Login obrigatório",
            mensagem = "Você precisa estar autenticado antes de comentar.",
            acoes = [
                {"texto": "Fazer Login", "url": "/login", "primario": True},
                {"texto": "Voltar aos Comentários", "url": "/comentarios", "primario": False},
            ]
        ), 401
    comentario = request.form.get("conteudo")
    autor = request.form.get("autor")
    if(comentario == "" or comentario is None):
        return render_template(
            "mensagem.html",
            codigo = 400,
            tipo = "aviso",
            badge = "Dados incompletos",
            titulo = "Comentário vazio",
            mensagem = "O comentário precisa ter conteúdo antes de ser publicado.",
            acoes = [
                {"texto": "Voltar aos Comentários", "url": "/comentarios", "primario": True},
            ]
        ), 400
    if(autor is None or autor == ""):
        return render_template(
            "mensagem.html",
            codigo = 400,
            tipo = "aviso",
            badge = "Dados incompletos",
            titulo = "Autor não informado",
            mensagem = "Defina o nome do autor para publicar seu comentário.",
            acoes = [
                {"texto": "Voltar aos Comentários", "url": "/comentarios", "primario": True},
            ]
        ), 400
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("insert into comentarios(usuario_id, autor, conteudo) values (?,?,?)", (session.get("usuario_id"), autor, comentario))
    conexao.commit()
    cursor.close()
    conexao.close()
    return redirect("/comentarios", 302)


@app.get("/painel_administrativo")
def perfil_admin():
    if(session.get("usuario_id") is None):
        return render_template(
            "mensagem.html",
            codigo = 401,
            tipo = "erro",
            badge = "Autenticação necessária",
            titulo = "Usuário não autenticado",
            mensagem = "Faça login para tentar acessar o painel administrativo.",
            acoes = [
                {"texto": "Fazer Login", "url": "/login", "primario": True},
                {"texto": "Voltar ao Início", "url": "/", "primario": False},
            ]
        ), 401
    if(session.get("papel_usuario") is None or session.get("papel_usuario") != "admin"):
        return render_template(
            "mensagem.html",
            codigo = 403,
            tipo = "erro",
            badge = "Área restrita",
            titulo = "Usuário sem autorização",
            mensagem = "Somente contas com papel administrativo podem acessar este painel.",
            acoes = [
                {"texto": "Voltar ao Início", "url": "/", "primario": True},
                {"texto": "Validar Flags", "url": "/flags", "primario": False},
            ]
        ), 403
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("select count(*) from comentarios")
    numero_comentarios = cursor.fetchone()
    cursor.execute("select id, usuario, papel from usuarios order by id")
    usuarios = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template("admin.html", total_comentarios = numero_comentarios[0], flag = FLAG_ADMIN, usuarios = usuarios)

"""

@app.get("/adminCorrigidoSessao")
def admin():
    if(session.get("usuario_id") is None or session.get("papel_usuario") is None):
        return "Usuario nao autenticado ", 401
    if(session.get("papel_usuario") != "admin"):
        return "Usuario sem autorizacao", 403
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("select count(*) from comentarios")
    numero_comentarios = cursor.fetchone()
    cursor.execute("select id, usuario, papel from usuarios order by id")
    usuarios = cursor.fetchall()
    cursor.close()
    conexao.close()

    return render_template("admin.html", total_comentarios = numero_comentarios[0], flag = FLAG_ADMIN, usuarios = usuarios)
    



@app.get("/adminCorrigidoBD")
def admin1():
    if(session.get("usuario_id") is None):
        return "Usuario nao autenticado ", 401
    try:
        id_usuario = session.get("usuario_id")
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute("select papel from usuarios where id = ?", (id_usuario,))
        papel = cursor.fetchone()
    
        if(papel is None or papel[0] != "admin"):
            return "Voce nao tem autorizacao para acessar esse painel", 403
    
        cursor.execute("select count(*) from comentarios")
        numero_comentarios = cursor.fetchone()
        cursor.execute("select id, usuario, papel from usuarios order by id")
        usuarios = cursor.fetchall()

        return render_template("admin.html", total_comentarios = numero_comentarios[0], flag = FLAG_ADMIN, usuarios = usuarios)
    
    finally: #O finally serve para obrigar a executar o que ta dentro dele, caso a funcao termine 
            cursor.close()
            conexao.close()
        
"""


@app.get("/buscar_usuarios")
def buscar_usuarios():
    termo = request.args.get("q")
    if(termo is None or termo == ""):
        return render_template("buscar_usuarios.html", termo = termo, resultados = [])
    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        
        cursor.execute(f"select id, usuario from usuarios where usuario like '%{termo}%'")
        #cursor.execute("select id, usuario from usuarios where usuario like ?", (f"%{termo}%",) )
        resultados = cursor.fetchall()
        return render_template("buscar_usuarios.html", termo = termo, resultados = resultados)
    finally:
        cursor.close()
        conexao.close()


#-----------------------------------------------------------------------------------------------------#


def montar_desafios_flags(flags_capturadas):
    rota_perfil = f"/perfil/{session.get('usuario_id')}" if session.get("usuario_id") else "/login"
    return [
        {
            "id": "flag1",
            "codigo": "FLAG 01",
            "titulo": "Controle de Acesso (IDOR)",
            "descricao": "Investigue o controle de acesso entre perfis de usuários comuns na aplicação.",
            "rota": rota_perfil,
            "capturada": "flag1" in flags_capturadas, 
        },
        {
            "id": "flag2",
            "codigo": "FLAG 02",
            "titulo": "Autenticação & Acesso Restrito",
            "descricao": "Analise o fluxo de autenticação e investigue áreas ocultas da aplicação.",
            "rota": None,
            "capturada": "flag2" in flags_capturadas,
        },
        {
            "id": "flag3",
            "codigo": "FLAG 03",
            "titulo": "SQL Injection (Extração de Dados)",
            "descricao": "Explore o mecanismo de pesquisa no diretório de usuários para extrair um segredo oculto.",
            "rota": "/buscar_usuarios",
            "capturada": "flag3" in flags_capturadas,
        },
    ]


def validar_flag_backend(flag_enviada):
    if (not flag_enviada):
        return None

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        # Flag 1 (IDOR): consulta a nota_privada do usuario 'teste' no banco
        cursor.execute("SELECT nota_privada FROM usuarios WHERE usuario = ?", ("teste",))
        linha_teste = cursor.fetchone()
        if (linha_teste is not None and linha_teste[0]):
            correspondencia = re.search(r"FLAG\{[^}]+\}", linha_teste[0])
            flag1_real = correspondencia.group(0).strip() if correspondencia else linha_teste[0].strip()
            if (flag_enviada == flag1_real):
                return ("flag1", "Flag 1 (IDOR)")

        # Flag 2 (SQLi Auth Bypass / Painel Admin): compara com FLAG_ADMIN do .env
        if (FLAG_ADMIN is not None and flag_enviada == FLAG_ADMIN.strip()):
            return ("flag2", "Flag 2 (Acesso Privilegiado)")

        # Flag 3 (SQLi UNION-based): consulta os valores na tabela segredos do banco
        cursor.execute("SELECT valor FROM segredos")
        for linha in cursor.fetchall():
            if (linha[0] and flag_enviada == linha[0].strip()):
                return ("flag3", "Flag 3 (SQLi UNION)")
    finally:
        cursor.close()
        conexao.close()

    return None


@app.get("/flags")
def mostrar_flags():
    flags_capturadas = session.get("flags_capturadas", [])
    desafios = montar_desafios_flags(flags_capturadas)
    return render_template(
        "flags.html",
        desafios = desafios,
        total_capturadas = len(flags_capturadas),
        feedback = None
    ), 200


@app.post("/flags")
def validar_flags():
    flag_enviada = (request.form.get("flag") or "").strip()
    flags_capturadas = list(session.get("flags_capturadas", []))

    if (flag_enviada == ""):
        feedback = {"tipo": "warning", "mensagem": "Informe uma flag antes de validar."}
    else:
        resultado = validar_flag_backend(flag_enviada)
        if (resultado is None):
            feedback = {"tipo": "error", "mensagem": "Flag inválida. Continue investigando o laboratório!"}
        else:
            chave_flag, nome_flag = resultado
            if (chave_flag in flags_capturadas):
                feedback = {"tipo": "info", "mensagem": f"{nome_flag} já foi validada anteriormente nesta sessão."}
            else:
                flags_capturadas.append(chave_flag)
                session["flags_capturadas"] = flags_capturadas
                feedback = {"tipo": "success", "mensagem": f"Parabéns! {nome_flag} validada e registrada no placar!"}

    desafios = montar_desafios_flags(flags_capturadas)
    return render_template(
        "flags.html",
        desafios = desafios,
        total_capturadas = len(flags_capturadas),
        feedback = feedback
    ), 200


@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    return render_template(
        "mensagem.html",
        codigo = 404,
        tipo = "aviso",
        badge = "Não encontrado",
        titulo = "Página não encontrada",
        mensagem = "O endereço solicitado não existe no VulnerableLab.",
        acoes = [
            {"texto": "Voltar ao Início", "url": "/", "primario": True},
        ]
    ), 404


def conectar_banco():
    conexao = sqlite3.connect(app.config["DATABASE"])
    return conexao