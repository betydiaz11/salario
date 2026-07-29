# Programa 4: Cálculo del salario neto con descuento y valores predefinidos
def calcular_salario():
    print("Calcula el salario neto")
    
    # Valores ya definidos: $10,000 de salario bruto y 10% de descuento
    salario_bruto = 10000
    descuento = 10

    # Cálculos
    monto_descuento = salario_bruto * (descuento / 100)
    salario_neto = salario_bruto - monto_descuento

    # Resultados
    print("\nResultados:")
    print(f"Salario bruto: ${salario_bruto}")
    print(f"Porcentaje de descuento: {descuento}%")
    print(f"Descuento aplicado: ${monto_descuento}")
    print(f"Salario neto: ${salario_neto}\n")

if __name__ == "__main__":
    calcular_salario()