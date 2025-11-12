import streamlit as  st
from controller.livro_controller import cadastrar_livro, obter_livro
from dados.database import criar_tabela
from controller.usuario_controller import criar_usuario, mostrar_usuarios


#Cria tabela na inicialização

criar_tabela ()
st.title("Cadastro de livros")

#Formulario
st.subheader("Adicionar novo livro")
with st.form("form_livro"):
    isbn = st.text_input ("ISBN")
    titulo = st.text_input ("TITULO")
    submitted = st.form_submit_button("Cadastrar")

if submitted:
    mensagem = cadastrar_livro (isbn, titulo)
    st.success(mensagem)


#listangem

st.subheader ("Livros cadastrado")
livros = obter_livro()

if livros:
    for l in livros:
        st.write(f"**ISBN:**{l[0]} | **titulo:**{l[1]}")
else:
    st.info ("Nenhum livro cadastrado ainda")


# Usuario
st.header("Cadastro de Usuário")

cpf = st.text_input("CPF")
nome = st.text_input("Nome")
id = st.text_input("ID")

if st.button("Cadastrar Usuário"):
    criar_usuario(cpf, nome, id)
    st.success("Usuário cadastrado com sucesso!")

st.divider()
st.header("Usuários Cadastrados")

for u in mostrar_usuarios(): 
    st.write(f"ID: {u.id} | Nome: {u.nome} | CPF: {u.cpf}")

