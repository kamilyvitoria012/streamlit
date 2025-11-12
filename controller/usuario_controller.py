# controllers/usuario_controller.py
from service import usuario_service as service

def criar_usuario(cpf, nome, id):
    return service.cadastrar_usuario(cpf, nome, id)

def mostrar_usuarios():
    return service.listar_usuarios()

def procurar_usuario(cpf):
    return service.buscar_por_cpf(cpf)
