import json

def carregar_dados():
    try:
        with open('dados_usuarios.json', 'r') as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecoderError):
        return []

def salvar_dados(dados): 
    try:
        with open('dados_usuarios.json', 'w') as arquivo:
            json.dump(dados, arquivo, indent=4)
        print("\n✅ Dados salvos com sucesso!")
    except IOError:
        print("\n❌ Erro ao tentar salvar o arquivo!")
        
def usuario_existe(lista_de_usuarios, novo_nome):
    for usuario in lista_de_usuarios:
        nome_existente = usuario.get('nome')
        
        if nome_existente == novo_nome:
            return True
    return False

def remover_duplicados(lista_de_usuarios):
    nomes_vistos= set()
    lista_unica = []
    
    for usuario in lista_de_usuarios:
        nome = usuario.get('nome', '').strip()
        
        if nome and nome not in nomes_vistos:
            nomes_vistos.add(nome)
            lista_unica.append(usuario)
    return lista_unica

def executar_cadastro(lista):
    print("\n --- Novo Cadastro ---")
    novo_usuario ={}
    novo_usuario['nome'] = input('Digite seu nome: ')
    
    if usuario_existe(lista, novo_usuario):
        print(f"\n🛑 ERRO: O usuário {novo_usuario['nome']} já existe na base de dados.")
    else:
        novo_usuario['idade'] = input('\n Digite sua idade: ')
        novo_usuario['curso'] = input('\n Digite seu curso: ')     
        lista.append(novo_usuario)
        print(lista)
        salvar_dados(lista)          
