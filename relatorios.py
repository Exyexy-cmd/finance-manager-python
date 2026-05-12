def somando_receita(dict_receita_definitivo, total):
    print("Somando...")
    for item in dict_receita_definitivo.values():
        total = total + item["valor"]
    return total

def somando_gastos(dict_gastos_definitivo, total):
    print("Somando...")
    for item in dict_gastos_definitivo.values():
        total = total + item["valor"]
    return total