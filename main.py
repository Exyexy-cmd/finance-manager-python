
from dados import *
from cadastro import *
from relatorios import *
from filtro import *
import json
import datetime

gastos_definitivos = carregar_dados("dados/gasto.json")
receita_definitiva = carregar_dados("dados/receitas.json")

escolha = 0

print("\n---Iniciando Sistema!---\n")
while escolha in range(0, 11):
    try:
        print("Oque gostaria de fazer?\n(Digite o numero correspondente a opção)\n[1] Adicionar gasto\n[2] Adicionar receita\n[3] Total de receita\n[4] Total de gastos\n[5] Subtrair gasto na receita\n[6] Filtrar gastos por categoria\n[7] Limpar receitas\n[8] Limpar gastos\n[9] Listar cadastros\n[10] Listar receitas\n[11] Sair\n\n")
        escolha = int(input("Digite sua opção: "))

        if escolha == 1:
            cadastrando_dados(gastos_template, gastos_definitivos)
            print(f"Retornando para o menu.\n")

        elif escolha == 2:
            cadastrando_receita(dados_receita, receita_definitiva)
            print(f"Retornando para o menu.\n")
        
        elif escolha == 3:
            total_da_soma = somando_receita(receita_definitiva, 0)
            print(f"O total de receita é de: {total_da_soma}")
            print(f"Retornando para o menu.\n")

        elif escolha == 4:
            total_da_soma = somando_gastos(gastos_definitivos, 0)
            print(f"O total de gastos é de: {total_da_soma}")
            print(f"Retornando para o menu.\n")

        elif escolha == 5:
            total_r = somando_receita(receita_definitiva, 0)
            total_g = somando_gastos(gastos_definitivos, 0)
            saldo = total_r - total_g
            print(f"\n--- Resumo Financeiro ---")
            print(f"Receitas: R$ {total_r:.2f}")
            print(f"Gastos:   R$ {total_g:.2f}")
            print(f"Saldo:    R$ {saldo:.2f}\n")

        elif escolha == 6:
            categoria = input("Digite a categoria que dejesa filtrar: (alimentacao - lazer - compras) ")
            filtrando_categoria(gastos_definitivos, categoria)
        
        elif escolha == 7:
            print("Limpando receitas...")
            limpar_dados("dados/receitas.json")
            receita_definitiva.clear()
            print("Sucesso! arquivo limpo.")

        elif escolha == 8:
            print("Limpando gastos...")
            limpar_dados("dados/gasto.json")
            gastos_definitivos.clear()
            print("Sucesso! arquivo limpo.")

        elif escolha == 9:
            print("--Listando Dados!--")
            listando_itens(gastos_definitivos)

        elif escolha == 10:
            print("--Listando Dados!--")
            listando_itens(receita_definitiva)

        else:
            print("Até a proxima!!!")
            break

    except ValueError:
        print("Digite apenas o solicitado!")
        break
    


