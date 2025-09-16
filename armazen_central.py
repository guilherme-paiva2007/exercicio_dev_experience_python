# Guilherme, Gabriel, Ana Lívia

estoque_atual = {
    "lapis": 250,
    "caderno": 400,
    "caneta": 350,
    "lapiseira": 150,
    "cola": 250,
    "regua": 200,
    "apontador": 250,
    "borracha": 400,
}

movimentacoes_dia: list[tuple] = [
    ("lapis", "entrada", 30),
    ("caderno", "saida", 150),
    ("caderno", "saida", 120),
    ("cola", "entrada", 50),
    ("lapiseira", "saida",  120),
    ("cola", "entrada", 100),
    ("apontador", "saida", 100),
    ("caneta", "entrada", 50),
    ("borracha", "saida", 200),
    ("regua", "saida", 120),
    ("lapiseira", "entrada", 10),
    ("apontador", "entrada", 50),
    ("regua", "saida", 40),
    ("borracha", "saida", 160),
    ("massinha", "entrada", 10),
    ("caneta", "entrada", 20),
    ("lapis", "entrada", 30)
]

def aplicar_movimentacoes_iniciais():
    for movimentacao in movimentacoes_dia:
        aplicar_movimentacao(movimentacao)

def aplicar_movimentacao(movimentacao: tuple):
    produto = movimentacao[0]
    tipo = movimentacao[1]
    valor = movimentacao[2]

    if (produto not in estoque_atual):
        estoque_atual[produto] = 0

    match tipo:
        case "entrada":
            estoque_atual[produto] += valor
        case "saida":
            estoque_atual[produto] -= valor
    
    if (estoque_atual[produto] < 0):
        estoque_atual[produto] = 0

def listar_nivel_baixo():
    nivel_baixo = []

    for produto, quantidade in estoque_atual.items():
        if (quantidade <= 50):
            nivel_baixo.append(produto)
    
    return nivel_baixo

def relatorio():
    tamanho_maior_nome = 0

    for produto in estoque_atual.keys():
        if len(produto) > tamanho_maior_nome:
            tamanho_maior_nome = len(produto)

    print("\nPRODUTOS NO ESTOQUE:\n")

    for produto, quantidade in estoque_atual.items():
        space = (tamanho_maior_nome - len(produto)) * " "
        
        print(f" - {produto}{space}    {quantidade}")

    baixo_nivel = listar_nivel_baixo()
    
    print("\nPRODUTOS COM BAIXO NÍVEL:\n")

    for produto in baixo_nivel:
        space = (tamanho_maior_nome - len(produto)) * " "
        
        print(f" - {produto}{space}    {estoque_atual[produto]}")
    
    if len(baixo_nivel) == 0:
        print("Nenhum produto com baixo nível")
    
    print("\n")

def ajuda():
    print("""
 - ajuda                               mostra essa lista de comandos
 - relatorio                           exibe o relatório atual do estoque
 - adicionar <produto> <quantidade>    adiciona uma quantidade de um produto, se não existe, o cria
 - remover <produto> <quantidade>      remove uma quantidade de um produto
 - sair                                encerra o programa
""")

def adicionar_produto(produto: str, quantidade: int) -> bool:
    if (produto not in estoque_atual):
        estoque_atual[produto] = 0
    
    estoque_atual[produto] += quantidade

    movimentacoes_dia.append((produto, "entrada", quantidade))
    return True

def remover_produto(produto: str, quantidade: int) -> bool:
    if (produto not in estoque_atual):
        print("Impossível remover produto que não existe")
        return False

    estoque_atual[produto] -= quantidade

    if (estoque_atual[produto] < 0):
        estoque_atual[produto] = 0

    movimentacoes_dia.append((produto, "saida", quantidade))
    return True

aplicar_movimentacoes_iniciais()

relatorio()

def cli():
    print("""---- ARMAZEN CENTRAL ----""")
    ajuda()

    while True:
        entrada = input("> ").strip()

        if (len(entrada) == 0):
            continue

        split = entrada.split(" ")

        comando = split[0]
        
        match comando:
            case "ajuda":
                ajuda()
            case "relatorio":
                relatorio()
            case "sair":
                print("Finalizando...")
                exit()
            case "adicionar":
                if (len(split) < 3):
                    print("Parâmetros insuficientes para adicionar produto")
                    continue
                
                produto = split[1]
                if (len(produto) == 0):
                    print("Nome do produto não pode estar vazio")
                
                quantidade = split[2]
                try:
                    quantidade = int(quantidade)
                except:
                    print("Quantidade precisa ser um valor inteiro")
                    continue
                
                if adicionar_produto(produto, quantidade):
                    print(f"\nProduto {produto} adicionado em quantidade {quantidade}\n")
            case "remover":
                if (len(split) < 3):
                    print("Parâmetros insuficientes para remover produto")
                    continue
                
                produto = split[1]
                if (len(produto) == 0):
                    print("Nome do produto não pode estar vazio")
                
                quantidade = split[2]
                try:
                    quantidade = int(quantidade)
                except:
                    print("Quantidade precisa ser um valor inteiro")
                    continue
                
                if remover_produto(produto, quantidade):
                    print(f"\nProduto {produto} removido em quantidade {quantidade}\n")
            case _:
                print("Comando não encontrado, digite ajuda para ver os comandos disponíveis.")

cli()