print("\033c")

total_trabajadores = 0
monto_total_sueldos_netos = 0
desea_continuar = "S"

print("--- SISTEMA DE CONTROL DE SUELDOS ---")


while desea_continuar.upper() == "S":

    nombre = input("\nIngrese el nombre del trabajador: ")
    horas_trabajadas = float(input("Ingrese el número de horas trabajadas: "))
    sueldo_por_hora = float(input("Ingrese el sueldo por hora: "))
    
    sueldo_base = horas_trabajadas * sueldo_por_hora
    
    if horas_trabajadas == 10:
        porcentaje_aumento = 0.20  
    elif horas_trabajadas == 15:
        porcentaje_aumento = 0.30  
    elif horas_trabajadas == 20:
        porcentaje_aumento = 0.15  
    elif horas_trabajadas > 25:
        porcentaje_aumento = 0.08  
    else:
        porcentaje_aumento = 0.00  
        

    aumento = sueldo_base * porcentaje_aumento
    sueldo_neto = sueldo_base + aumento
    
    
    print(f"\n--- Resultados para {nombre} ---")
    print(f"Aumento a pagar: ${aumento:,.2f}")
    print(f"Sueldo neto cobrado: ${sueldo_neto:,.2f}")
    
    
    total_trabajadores += 1
    monto_total_sueldos_netos += sueldo_neto
    
    
    desea_continuar = input("\n¿Desea ingresar otro trabajador? (S/N): ")

print("\n========================================")
print("           REPORTE FINAL                ")
print("========================================")
print(f"Cantidad total de trabajadores ingresados: {total_trabajadores}")
print(f"Monto total de sueldos netos de todos los trabajadores: ${monto_total_sueldos_netos:,.2f}")
print("========================================")