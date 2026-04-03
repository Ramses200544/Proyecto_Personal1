"""Sistema de clientes en tienda parte 2"""

clientes = [{"nombre":"Ramses", "pedidos": [120, 240, 260]},
            {"nombre":"Giovanni", "pedidos":[245, 670, 340]},
            {"nombre":"Francisco", "pedidos": [350, 230, 870]}]


def total_pagar(cliente): # Función para recibir cliente y calcular el pedido de cada uno
    total = 0
    for pedido in cliente["pedidos"]:
        total += pedido
    return total

def mostrar_clientes(clientes): # Función para iterar cada cliente de la lista
    for cliente in clientes:
        total = total_pagar(cliente)
        print(f"El cliente: {cliente["nombre"]} paga: {total}")

mostrar_clientes(clientes) # Mostrar resultado total del pago de cada cliente


    
