from tabelas import sessionlocal,Usuario,Nota

db =sessionlocal()

def criar_novo_usuario_e_nota() :
    """exemplo de como CRIAR dados."""
    novo_usuario = Usuario(
        nome="isabella sorroche",
        email="isabellasorroche@gmail.com",
        senha_hash="hash_super_seguro"
    )    
    db.add (novo_usuario)
    db.commit()
    print (f"usuário'{novo_usuario.nome}'criado com ID:{novo_usuario.id}")

    nova_nota= Nota(
    titulo="minha primeira nota com docker",
    conteudo="émuito mais facil do que escrever docker na mão",
    autor=novo_usuario
)
    db.add(nova_nota)
    db.commit()
    print (f"nota'{nova_nota.titulo}'criada para {novo_usuario.nome}.")
def ler_dadoas ( nome):
    """exemplo de como LER dados."""
    user= db.QUERY(Usuario).filter (Usuario.nome == nome) .first()
    if user:
        print (f"encontreio(a):{user.nome}(email:{user.email})")

        print("Notas do user:")
        for nota in user.notas:
         print(F" -título:{nota.titulo}(ID: {nota.id})")

    else:
        print ("Usuario(a)não encontado.")
def atualizar_nota(id_nota):
    """Exemplo de como ATUALIZAR dados."""

    nota_para_editar = db.query(Nota).filter(Nota.id == id_nota).first()

    if nota_para_editar:
        print(f"Título original: '{nota_para_editar.titulo}'")

        nota_para_editar.titulo = "Lista de anotações ATULIZADA!"

        db.commit()
        print(f"Título novo: '{nota_para_editar.titulo}'")

    else:
        print("Nota com ID %d nçao encontrada." % id_nota)
