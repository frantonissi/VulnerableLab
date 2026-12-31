import pytest
import sqlite3
from app import app,FLAG_ADMIN


@pytest.fixture
def site_na_memoria(tmp_path): #esse nome eu passo como parametro nas funções que eu quiser usar minha estrutura fixa
    app.config["TESTING"] = True
    app.config["DATABASE"] = str(tmp_path/"banco_temporario.db")

    conexao = sqlite3.connect(app.config["DATABASE"])
    with open("database/schema.sql", encoding="utf-8") as arquivo:
        conexao.executescript(arquivo.read()) 
    with open("database/seed.sql", encoding="utf-8") as arquivo:
        conexao.executescript(arquivo.read())
    conexao.commit()
    conexao.close()
    return app.test_client() #navegador em memoria para as funcoes do teste usar


def test_inicio(site_na_memoria):
    resposta = site_na_memoria.get("/")
    assert resposta.status_code == 200    
    assert "VulnerableLab" in resposta.get_data(as_text=True)

def test_login_valido(site_na_memoria):
    resposta = site_na_memoria.post("/login", data={'usuario':"Admin", 'senha':"admin123"})
    assert resposta.status_code == 200
    resposta = site_na_memoria.get("/painel")
    assert resposta.status_code == 200

def test_login_invalido(site_na_memoria):
    resposta = site_na_memoria.post("/login", data={'usuario':"admin", 'senha':"audimin123"})
    assert resposta.status_code == 401
    resposta = site_na_memoria.get("/painel")
    assert resposta.status_code == 401
    
def test_sqli_login_bypass(site_na_memoria):
    resposta = site_na_memoria.post("/login", data={'usuario':"' OR 1=1 --", 'senha':"qualquercoisa"})
    assert resposta.status_code == 200
    resposta = site_na_memoria.get("/painel")
    assert resposta.status_code == 200

def test_sqli_union_capture_flag3(site_na_memoria):
    resposta = site_na_memoria.get("/buscar_usuarios", query_string={"q":"'UNION select id, valor from segredos--"})
    assert resposta.status_code == 200
    assert "FLAG" in resposta.get_data(as_text=True)

def test_idor_perfil_captura_flag1(site_na_memoria):
    cadastro = site_na_memoria.post("/cadastro", data={'usuario': "atacante", 'senha': "123"})
    assert cadastro.status_code == 201

    login = site_na_memoria.post("/login", data={'usuario': "atacante", 'senha': "123"})
    assert login.status_code == 200

    perfil_admin = site_na_memoria.get("/perfil/1")
    assert perfil_admin.status_code == 403

    perfil_vitima = site_na_memoria.get("/perfil/2")
    assert perfil_vitima.status_code == 200
    assert "FLAG" in perfil_vitima.get_data(as_text=True)

def test_escalacao_vertical_admin_captura_flag2(site_na_memoria):
    resposta = site_na_memoria.get("/painel_administrativo")
    assert resposta.status_code == 401
    resposta = site_na_memoria.post("/login", data={'usuario':"teste", 'senha':"abc123"})
    assert resposta.status_code == 200
    resposta = site_na_memoria.get("/painel_administrativo")
    assert resposta.status_code == 403
    resposta = site_na_memoria.post("/login", data={'usuario':"Admin", 'senha':"admin123"})
    resposta = site_na_memoria.get("/painel_administrativo")
    assert resposta.status_code == 200
    assert "FLAG" in resposta.get_data(as_text=True)

def test_reflected_xss_busca(site_na_memoria):
    resposta = site_na_memoria.get("/busca", query_string={"q":"<script>alert(1)</script>"})
    assert resposta.status_code == 200
    assert "<script>alert(1)</script>" in resposta.get_data(as_text=True)

def test_stored_xss_comentarios(site_na_memoria):
    login = site_na_memoria.post("/login", data={'usuario':"teste", 'senha':"abc123"})
    assert login.status_code == 200
    comentario = site_na_memoria.post("/comentarios", data={"autor":"joao", "conteudo":"<script>alert(1)</script>" })
    assert comentario.status_code == 302
    assert comentario.headers.get("Location") == "/comentarios"
    comentario_xss = site_na_memoria.get("/comentarios")
    assert comentario_xss.status_code == 200
    assert "<script>alert(1)</script>" in comentario_xss.get_data(as_text=True)






