# Lista global onde ficarão armazenados todos os contatos cadastrados
lista_contatos = []

# Função responsável por validar o nome para não ser vazio
def validar_nome(nome):
    if not nome.strip():
        return False
    return True    

# Função responsável por validar o número de telefone informado pelo usuário
def validacao_telefone(telefone):
    
    # Caracteres que serão removidos do telefone (espaços, hífen e parênteses)
    remover_caracteres = (" - ()")
    
    # Cria uma tabela de tradução para remover os caracteres acima
    tabela_traducao = str.maketrans('', '', remover_caracteres)
    
    # Remove os caracteres indesejados do telefone
    a = telefone.translate(tabela_traducao)
    
    # Verifica se o telefone possui exatamente 11 dígitos e se todos são números
    if len(a) == 11 and a.isdigit():
        return True
    else:
        return False      

# Função para verificar se o telefone já existe na lista de contatos
def telefone_duplicado(telefone):          
    
    # Percorre todos os contatos cadastrados
    for contato in lista_contatos:
        
        # Verifica se o telefone informado já está salvo
        if contato['Telefone'] == telefone:  
            return True 
    
    # Retorna False caso o telefone não seja encontrado
    return False                                        

# Função responsável por cadastrar um novo contato
def cadastrar_contatos():
              
    # Loop para garantir que o telefone seja válido antes de salvar
    while True:
    
        # Solicita o nome do contato
        nome = input("Digite o nome: ")   
             
        # Solicita o número de telefone
        telefone = input("Digite o número de telefone: ")
        
        # Valida o formato do nome 
        if not validar_nome(nome):
            print("Nome inválido...")
            continue 
                 
        # Valida o formato do telefone
        if not validacao_telefone(telefone):
            print("Número inválido ...")
            continue 
        
        # Verifica se o telefone já existe na lista
        if telefone_duplicado(telefone):
            print("Número já existe na lista.")
            continue 
        
        # Cria um dicionário com os dados do contato
        conv_dici = {"Nome": nome, "Telefone": telefone}
        
        # Adiciona o contato à lista global
        lista_contatos.append(conv_dici)
        
        # Confirmação para o usuário
        print("Número salvo!")
        break

# Função responsável por listar todos os contatos cadastrados
def listar_contatos():
    
    # Verifica se a lista está vazia
    if not lista_contatos:
        print("Não há contatos salvos.")
        return 
    
    # Percorre e exibe cada contato
    for contato in lista_contatos:
        print(f"Nome do contato: {contato['Nome']} | Número de Telefone: {contato['Telefone']}")

# Função para buscar um contato pelo nome
def buscar_contato():
    
    # Solicita o nome para pesquisa e normaliza o texto
    buscar_nome = input("Pesquisar nome: ").lower().strip()
    
    # Variável de controle para saber se encontrou o contato
    encontrado = False
      
    # Percorre a lista de contatos
    for contato in lista_contatos:
        
        # Verifica se o nome corresponde ao buscado
        if contato['Nome'].lower() == buscar_nome:
            print("Nome do contato:", contato['Nome'], "Telefone:", contato['Telefone'])
            encontrado = True
          
    # Caso nenhum contato seja encontrado
    if not encontrado:
        print("Contato não encontrado na lista.")

# Função responsável por remover um contato pelo nome
def remover_contato():
    
    # Solicita o nome do contato a ser removido
    contato_aremover = input("Nome a ser excluído: ").lower().strip()
    
    # Variável de controle para exclusão
    excluir = False
    
    # Percorre a lista usando índice
    for indice, contato in enumerate(lista_contatos):
        
        # Verifica se o nome corresponde
        if contato['Nome'].lower() == contato_aremover:
            
            # Remove o contato da lista
            lista_contatos.pop(indice)
            print("Contato excluído!")
            excluir = True
            break
            
    # Caso o contato não exista
    if not excluir:
        print("Contato inexistente.")

# Função que exibe o menu principal do sistema
def menu():
    
    # Loop principal do sistema
    while True:
        
        print("O que deseja?")
        
        # Menu de opções
        opcoes = input(
            "1: Salvar Contato\n"
            "2: Listar Contatos\n"
            "3: Buscar Contato\n"
            "4: Remover Contato\n"
            "5: Sair\n"
            "Digite somente o número da opção\n"
        )
        
        # Opção de cadastro
        if opcoes == "1":
            cadastrar_contatos()
        
        # Opção de listagem
        elif opcoes == "2":
            listar_contatos()
        
        # Opção de busca
        elif opcoes == "3":
            buscar_contato()
        
        # Opção de remoção
        elif opcoes == "4":
            remover_contato()
        
        # Encerrar o programa
        elif opcoes == "5":
            print("Saindo...")
            break
        
        # Tratamento de opção inválida
        else:
            print("Opção inválida. Digite novamente apenas o número da opção.")