"""Sistema de clientes en tienda parte 1"""

clientes = [{"nombre":"Ramses", "pedidos": [120, 240, 260]},
            {"nombre":"Giovanni", "pedidos":[245, 670, 340]},
            {"nombre":"Francisco", "pedidos": [350, 230, 870]}]

for cliente in clientes: # Iterar cada cliente de nuestra lista
    total = 0
    for pedido in cliente["pedidos"]: # Iterar cada pedido de cliente iterado en el bucle anterior
        total += pedido
    print(f"El cliente: {cliente["nombre"]} paga: {total}")

