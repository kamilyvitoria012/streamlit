from model.usuario_model import Usuario

usuarios = []

def cadastrar_usuario(cpf, nome, id):
    novo = Usuario(cpf, nome, id)
    usuarios.append(novo)
    return novo

def listar_usuarios():
    return usuarios

def buscar_por_cpf(cpf):
    for u in usuarios:
        if u.cpf == cpf:
            return u
    return None
