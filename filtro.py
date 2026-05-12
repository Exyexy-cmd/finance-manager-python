def filtrando_categoria(dict_gastos, categoria_procurada):
    print(f"\n--- Gastos na categoria: {categoria_procurada} ---")
    encontrou = False
    
    for gasto in dict_gastos.values():
        if gasto["categoria"].lower() == categoria_procurada.lower():
            print(f"Descrição: {gasto['descricao']} | Valor: R$ {gasto['valor']:.2f} | Data: {gasto['data']}")
            encontrou = True
            
    if not encontrou:
        print("Nenhum gasto encontrado para esta categoria.")
