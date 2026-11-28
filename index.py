def limpa_tela ():
    import os
    os.system("cls")

def main():
    print("Sistema inciado com sucesso...")

    produto={
        "codigo": "001",
        "nome": "camisa azul",
        "preco": 1.85
    }

    print(produto["codigo"])
    print(produto["nome"])
    print(produto["preco"])

    print("Feito by Nunes - Não denunciar =)")





limpa_tela()
main()      