from flask import Flask, render_template, request #importa a classe Flask que vai ser usada para implementar o servidor web
import sqlite3
from flask import session;
import os
from flask import redirect

from dotenv import load_dotenv
load_dotenv()




app = Flask(__name__)  #- Flask(__name__) cria a aplicação usando o nome do módulo Python atual como referência.
                       #Cria a instância da aplicação. O __name__ informa ao Flask o nome do módulo Python atual, 
                       #ajudando o framework a localizar recursos da aplicação.
app.secret_key = os.getenv("FLASK_SECRET_KEY")
FLAG_ADMIN = os.getenv("FLAG_ADMIN")


@app.get("/") #É um decorador que associa a rota / a uma função que responde a requisições HTTP do tipo GET. (basicamente, se procurar apenas o diretorio /, ele retorna a funcao inicio)
def inicio(): #Função do python que vai ser executada quando alguem acessar essa rota
    return "<h1>VulnerableLab</h1><p>Meu laboratório de segurança web.</p>"

@app.get("/sobre") #decorador que associa a rota /sobre
def sobre():
    return "<h1>Sobre o meu projeto: </h1><p>Esse é um projeto desenvolvido por Francisco Tóro Tonissi que tem o intuito de mostrar no mundo real vulnerabilidades listadas pela OWASP e também como mitiga-las, fique a vontade para usa-lo para estudos o tanto que desejar</p>", 200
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


@app.get("/usuarios")
def mostrar_usuarios():
    conexao = sqlite3.connect("database/vulnerablelab.db") #cria uma conexão com o banco de dados
    cursor = conexao.cursor() #objeto que usamos para executar comandos SQL e recuperar seus resultados, ele meio que vai indo 1 por 1 nas linhas 

    cursor.execute("SELECT id, usuario FROM usuarios ORDER BY id")
    usuarios = cursor.fetchall()
    cursor.close()
    conexao.close() 
    return render_template("usuarios.html", usuarios = usuarios) #passa o nome da variavel lá do html, como ta com for varrendo a variavel usuarios, passa usuarios
    

@app.get("/cadastro")
def mostrar_cadastro():
    return render_template("cadastro.html")

@app.post("/cadastro")
def processar_cadastro():
    
    usuario = request.form.get("usuario") #pega a informação que foi enviada pelo metodo post
    senha = request.form.get("senha")
    conexao = sqlite3.connect('database/vulnerablelab.db')
    cursor = conexao.cursor()
    cursor.execute("insert into usuarios(usuario, senha) values(?, ?)", (usuario, senha))
    conexao.commit()
    cursor.close()
    conexao.close()
    

    return "Usuário cadastrado com sucesso!", 201


@app.get("/login")
def mostrar_login():
    return render_template("login.html")


@app.post("/login")
def processar_login():
    session.clear()
    usuario = request.form.get("usuario")
    senha = request.form.get("senha")    
    conexao = sqlite3.connect("database/vulnerablelab.db")
    cursor = conexao.cursor()
    cursor.execute(f"select * from usuarios where usuario = '{usuario}' and senha = '{senha}'")
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if (resultado is not  None):
        session["usuario_id"] = resultado[0]
        #
        # session:
        #   usuario_id = "papel definido no bd" // Funciona como um dicionario, aí a "palavra" usuario_id esta recebendo o "signficado" 1
        #
        #
        #
        session["papel_usuario"] = resultado[2]
        return "Login valido", 200

    else:
        return "Login invalido", 401
    

@app.get("/painel")
def existe_id():
    id_identificacao = session.get("usuario_id")
    if(id_identificacao is not None):
        return f" existe sessao autenticada {id_identificacao}", 200
    else:
        return "Nao existe sessao autenticada ", 401

@app.get("/logout")
def mostrar_logout():
    return render_template("logout.html")

@app.post("/logout")
def limpar_sessao():
    session.clear()
    return "Voce fez logout! ", 200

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
        return "Voce nao tem autenticacao", 401
    conexao = sqlite3.connect("database/vulnerablelab.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, usuario, papel, nota_privada FROM usuarios WHERE id = ?", (id_usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if(resultado is None):
        return "Erro", 404
    return render_template ("perfil.html", perfil = resultado)



@app.get("/busca")
def busca():
    termo = request.args.get("q")
    return render_template("busca.html", termo = termo)



@app.get("/comentarios")
def pagina_comentarios():
    conexao = sqlite3.connect("database/vulnerablelab.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, autor, conteudo FROM comentarios ORDER BY id")
    comentario = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template("comentarios.html", comentarios = comentario)

@app.post("/comentarios")
def adicionar_comentarios():
    if(session.get("usuario_id") is None):
        return "Precisa estar autenticado antes de comentar", 401
    comentario = request.form.get("conteudo")
    autor = request.form.get("autor")
    if(comentario == "" or comentario is None):
        return "Comentario precisa ter conteudo", 400
    if(autor is None or autor == ""):
        return "Defina o nome do autor", 400
    conexao = sqlite3.connect("database/vulnerablelab.db")
    cursor = conexao.cursor()
    cursor.execute("insert into comentarios(usuario_id, autor, conteudo) values (?,?,?)", (session.get("usuario_id"), autor, comentario))
    conexao.commit()
    cursor.close()
    conexao.close()
    return redirect("/comentarios", 302)


@app.get("/admin")
def perfil_admin():
    if(session.get("usuario_id") is None):
        return "Usuario nao autenticado", 401
    conexao = sqlite3.connect("database/vulnerablelab.db")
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
    conexao = sqlite3.connect("database/vulnerablelab.db")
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
        conexao = sqlite3.connect("database/vulnerablelab.db")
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


@app.get("/buscar-usuarios")
def buscar_usuarios():
    termo = request.args.get("q")
    if(termo is None or termo == ""):
        return render_template("buscar_usuarios.html", termo = termo, resultados = [])
    conexao = sqlite3.connect("database/vulnerablelab.db")
    cursor = conexao.cursor()
    try:
        
        cursor.execute(f"select id, usuario from usuarios where usuario like '%{termo}%'")
        resultados = cursor.fetchall()
        return render_template("buscar_usuarios.html", termo = termo, resultados = resultados)
    finally:
        cursor.close()
        conexao.close()


#anotacao: colcocar autorizacao no /admin para o idor funcionar só no perfil/1