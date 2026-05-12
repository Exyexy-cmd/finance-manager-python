import json
import datetime


def cadastrando_dados(template, definitivo):
    print("\nDigite sua proxima adição à lista: \n")
    novo_cadastro = template.copy()
    for chave in novo_cadastro.keys():
        try:
            if chave == "valor":
                novo_cadastro[chave] = float(input(f"Digite o valor: "))
            elif chave == "categoria":
                novo_cadastro[chave] = input("\nEscreva uma dentre as 5 para melhor filtragem futura:\n-Alimentação-\n-Lazer-\n-Compras-\n")
            elif chave == "data":
                novo_cadastro[chave] = convertendo_datahora()
            else:
                novo_cadastro[chave] = input(f"Digite o/a {chave}: ")
        except ValueError:
            print("Digite apenas o solicitado! tente novamente.")
            return

    id_contador = len(definitivo) +1
    nome_chave = f"Cadastro_{id_contador:02d}"

    dados_para_salvar = novo_cadastro.copy()
    dados_para_salvar["data"] = dados_para_salvar["data"].strftime("%d/%m/%Y")

    definitivo[nome_chave] = novo_cadastro

    definitivo_dicionario_temp = definitivo.copy()
    definitivo_dicionario_temp[nome_chave] = dados_para_salvar
    salvar_dados("dados/gasto.json", definitivo_dicionario_temp)

    print(f"Sucesso, {nome_chave} cadastrado!\n")


def cadastrando_receita(template_receita, receita_dicionario):
    print("\nDigite sua adicao de receita: \n")
    novo_cadastro = template_receita.copy()
    for chave in novo_cadastro.keys():
        try:
            if chave == "valor":
                novo_cadastro[chave] = float(input("Digite o valor: "))
            elif chave == "data":
                novo_cadastro[chave] = convertendo_datahora()
            else:
                novo_cadastro[chave] = input(f"Digite o/a {chave}: ")
        except ValueError:
            print("Digite apenas o solicitado! tente novamente.")
            return

    id_contador = len(receita_dicionario) +1
    nome_chave = f"Receita_{id_contador:02d}"

    dados_para_salvar = novo_cadastro.copy()
    dados_para_salvar["data"] = dados_para_salvar["data"].strftime("%d/%m/%Y")

    receita_dicionario[nome_chave] = novo_cadastro
    receita_dicionario_temp = receita_dicionario.copy()
    receita_dicionario_temp[nome_chave] = dados_para_salvar
    salvar_dados("dados/receitas.json", receita_dicionario_temp)

    print(f"Sucesso, {nome_chave} cadastrado!\n")

def carregar_dados(nome_arquivo):

    try:

        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:

            return json.load(arquivo)

    except FileNotFoundError:

        return {}
    

def salvar_dados(dict_1, dado):
    with open(dict_1, "w", encoding="utf-8") as arquivo:
        json.dump(dado, arquivo, indent=4, ensure_ascii=False)


def limpar_dados(nome_arquivo):

    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:

        json.dump({}, arquivo, indent=4)


def convertendo_datahora():

    data = input("Digite a data (dd/mm/yyyy): ")
    data = data.split('/')
    data = datetime.datetime(int(data[2]), int(data[1]), int(data[0]))
    return data

def listando_itens(dicionario):

    print("\n--- LISTA DE CADASTROS ---\n")

    for chave, item in dicionario.items():

        print(
            f"{chave} | "
            f"Categoria: {item['categoria']} | "
            f"Valor: R$ {item['valor']:.2f} | "
            f"Descrição: {item['descricao']} | "
            f"Data: {item['data']}"
        )