# RETOS INICIALES

# 0️Funcion que reciba tres numeros y devuelva la suma
def sumar_tres_numeros(num1, num2, num3):
    try:
        suma = num1 + num2 + num3
        return suma
    except ValueError:
        return " Error: Debes ingresar solo números válidos."

print(f"La suma de los tres números es: {sumar_tres_numeros(5, 10, 15)}")

# 1️Funcion que reciba tres numeros ingresados por el usuario y devuelva la suma
try:
    numero1 = float(input("Ingrese el primer número: "))
    numero2 = float(input("Ingrese el segundo número: "))
    numero3 = float(input("Ingrese el tercer número: "))

    def sumar_tres_numeros_usuario(numero1, numero2, numero3):
        return numero1 + numero2 + numero3

    print(f"La suma de los tres números ingresados es: {sumar_tres_numeros_usuario(numero1, numero2, numero3)}")

except ValueError:
    print(" Error: Debes ingresar solo números válidos.")



# 2Funcion que reciba los pasajes diarios y devuelva la suma
def pasajes_diarios(pasajeLun, pasajeMar, pasajeMie, pasajeJue, pasajeVie, pasajeSab):
    try:
        total_pasajes = pasajeLun + pasajeMar + pasajeMie + pasajeJue + pasajeVie + pasajeSab
        return total_pasajes
    except ValueError:
        return " Error: Debes ingresar valores numéricos para los pasajes."

print(f"El total de los pasajes gastados es de: {pasajes_diarios(1000,2000,3000,4000,5000,6000)}")


# Funcion que reciba el precio unitario y la cantidad vendida y devuelva el total de la venta
def precio_unitario(unitario, cantVendida):
    try:
        total_ventas = unitario * cantVendida
        return total_ventas
    except ValueError:
        return " Error: Los valores deben ser numéricos."

print(f"El total de la venta es de: {precio_unitario(1500,3)}")



# Funcion que reciba el costo unitario y el precio de venta y devuelva las ganancias
def costos_unitarios(CostUnitario, precioVentas):
    try:
        ganancias = precioVentas - CostUnitario
        return ganancias
    except ValueError:
        return " Error: Los valores deben ser numéricos."

print(f"Las ganancias totales fueron de: {costos_unitarios(2000,3000)}")



# Calcular el total a pagar de una nómina
def calcular_nomina(valor_hora, horas_trabajadas, deducciones_fondo, otras_deducciones, empleado_activo):
    try:
        if empleado_activo:
            salario_bruto = valor_hora * horas_trabajadas
            total_deducciones = deducciones_fondo + otras_deducciones
            salario_neto = salario_bruto - total_deducciones
            return salario_neto
        else:
            return "No se paga nómina a empleados inactivos"
    except ValueError:
        return "Error: Ingresa valores numéricos válidos."

print(f"El total a pagar de la nómina es: {calcular_nomina(20000, 160, 50000, 20000, False)}")



# Funcion que reciba el precio original y el descuento y devuelva el precio con descuento
def precio_original(PrecioOriginal, Descuento):
    try:
        precio_con_descuento = PrecioOriginal - Descuento
        return precio_con_descuento
    except ValueError:
        return " Error: Debes ingresar valores numéricos."

print(f"El precio total con descuento es: {precio_original(20000,5000)}")



# Funcion que reciba el precio original y el descuento en porcentaje y devuelva el precio con descuento
def precio_con_descuento(PrecioOriginal, DescuentoPorcentaje):
    try:
        descuento = PrecioOriginal * (DescuentoPorcentaje / 100)
        return PrecioOriginal - descuento
    except ValueError:
        return " Error: Debes ingresar valores numéricos."

print(f"El precio total con descuento es: {precio_con_descuento(20000,25)}")



# Calcule el saldo final del inventario
def saldo_final(SaldoInicial, CantidadesCompradas, CantidadesVendidas, CantidadesDadasBaja):
    try:
        return SaldoInicial + CantidadesCompradas - CantidadesVendidas - CantidadesDadasBaja
    except ValueError:
        return " Error: Debes ingresar solo números válidos."

print(f"El saldo final del inventario es: {saldo_final(100, 50, 30, 10)}")
