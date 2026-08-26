produto = {

    "codigo": 102,

    "nome": "Teclado sem fio",

    "preco": 79.9,

    "quantidade": 21,

}

estoque = []

estoque.append(produto)                                          # 1

print(estoque[0]["nome"])                                    # Teclado sem fio

print(estoque[0]["preco"] * estoque[0]["quantidade"])





def buscar_produto(estoque, codigo):

   

    for produto in estoque:

        if produto["codigo"] == codigo:

            return produto        # achou: sai na hora

    return None                   # percorreu tudo: não achou





estoque = [{"codigo": 102, "nome": "Teclado", "preco": 79.9, "quantidade": 10}]

# print(buscar_produto(estoque, 102))

# print(buscar_produto(estoque, 999))





def ler_inteiro_nao_negativo(mensagem):

    while True:

        try:

            valor = int(input(mensagem))

            if valor < 0:

                raise ValueError("o valor não pode ser negativo")

            return valor

        except ValueError as e:

            print(f"  [!] Entrada inválida: {e}")









def ler_texto(mensagem):

    while True:

        texto = input(mensagem).strip()

        if texto != "":

            return texto

        print("  [!] O campo não pode ficar vazio.")





def ler_preco_nao_negativo(mensagem):

    while True:

        try:

            texto = input(mensagem).replace(",", ".")

            valor = float(texto)

            if valor < 0:

                raise ValueError("o preço não pode ser negativo")

            return valor

        except ValueError as e:

            print(f"  [!] Entrada inválida: {e}")





def cadastrar_produto(estoque):

    print("\n--- Cadastrar Produto ---")

    codigo = ler_inteiro_nao_negativo("Código: ")



    if buscar_produto(estoque, codigo) is not None:

        print(f"  [!] Já existe um produto com o código {codigo}. Cadastro cancelado.")

        return



    nome = ler_texto("Nome: ")

    preco = ler_preco_nao_negativo("Preço (R$): ")

    quantidade = ler_inteiro_nao_negativo("Quantidade: ")



    produto = {

        "codigo": codigo,

        "nome": nome,

        "preco": preco,

        "quantidade": quantidade,

    }

    estoque.append(produto)

    print(f"  [ok] Produto '{nome}' cadastrado com sucesso.")



estoque = [{"codigo": 1527, "nome": "Teclado", "preco": 79.9, "quantidade": 10}]

print(cadastrar_produto(estoque))