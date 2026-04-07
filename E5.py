# Ejercicio 5
# Calculo del salario mensual con descuentos
# ALRO

# Datos
salario_diario = 500
dias_trabajados = 22

# Calculo del salario bruto
salario_bruto = salario_diario * dias_trabajados

# Descuentos
descuento_seguro = salario_bruto * 0.10
descuento_ahorro = salario_bruto * 0.05

# Salario neto
salario_neto = salario_bruto - (descuento_seguro +descuento_ahorro)

print("Salario bruto:", salario_bruto)
print("Descuanto por seguro:", descuento_seguro)
print("Descuento por ahorro:", descuento_ahorro)
print("Salario neto:", salario_neto)