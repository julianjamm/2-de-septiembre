def factura(producto):
    iva = 0.19
    if producto == 1:
        cantidad = int(input("¿cantidad que deseas? "))
        precio_pan = 400
        subtotal = cantidad * precio_pan
        total_iva = subtotal * iva
        total = subtotal + total_iva
        return f"Subtotal pan: {subtotal}\nIVA: {total_iva}\nTotal pan: {total}"
    elif producto == 2:
        cantidad = int(input("¿cantidad que deseas? "))
        precio_leche = 1500
        subtotal = cantidad * precio_leche
        total_iva = subtotal * iva
        total = subtotal + total_iva
        return f"Subtotal leche: {subtotal}\nIVA: {total_iva}\nTotal leche: {total}"
    elif producto == 3:
        cantidad = int(input("¿cantidad que deseas? "))
        precio_huevo = 800
        subtotal = cantidad * precio_huevo
        total_iva = subtotal * iva
        total = subtotal + total_iva
        return f"Subtotal huevos: {subtotal}\nIVA: {total_iva}\nTotal huevos: {total}"
    else:
        return "Opción no válida"

print("Seleccione el producto:\n 1 = Pan (400)\n 2 = Leche (1500)\n 3 = Huevos (800)")
producto = int(input("Ingrese el número del producto: "))
print(factura(producto))