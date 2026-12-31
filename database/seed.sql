insert into usuarios(usuario, papel, senha, nota_privada)
values ('Admin', 'admin', 'admin123', 'Nota interna do administrador (sem flag).');


insert into usuarios(usuario, papel, senha, nota_privada)
values ('teste', 'comum', 'abc123', 'Cofre interno: FLAG{221220261301}');

insert into segredos(nome, valor) values ('flag_sql_injection', 'FLAG{212726029922}');