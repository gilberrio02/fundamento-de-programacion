print("=" * 60)
print("           INFORME DE HORAS TRABAJADAS SEMANALES")
print("=" * 60)

# Datos de ejemplo — puedes cambiarlos por los tuyos
nombre = "Ana García"
horas_trabajadas = 45
valor_hora = 20000

# Cálculos
salario_bruto = horas_trabajadas * valor_hora
descuento = salario_bruto * 0.10  # 10% de descuento
salario_neto = salario_bruto - descuento

# Clasificación
if horas_trabajadas < 20:
    clasificacion = "Tiempo parcial"
elif horas_trabajadas <= 40:
    clasificacion = "Jornada completa"
else:
    clasificacion = "Horas extras incluidas"

# Mostrar resultados
print(f"Nombre: {nombre}")
print(f"Total Horas: {horas_trabajadas}")
print(f"Valor por hora: ${valor_hora:,.0f}")
print(f"Salario Bruto: ${salario_bruto:,.0f}")
print(f"Descuento (10%): ${descuento:,.0f}")
print(f"Salario Neto: ${salario_neto:,.0f}")
print(f"Clasificación: {clasificacion}")
print("=" * 60)