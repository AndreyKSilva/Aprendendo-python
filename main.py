from funcoes import carregar_dados, remover_duplicados, executar_cadastro

lista_de_usuarios = remover_duplicados(carregar_dados())
executar_cadastro(lista_de_usuarios)