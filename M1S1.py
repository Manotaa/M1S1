
nombre = input("Enter product name: ").strip()

while True:
    try:
        precio = float(input("Enter product price: "))
        if precio < 0:
            print("Price cannot be negative.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a valid number.")

while True:
    try:
        cantidad = int(input("Enter product quantity: "))
        if cantidad < 0:
            print("Quantity cannot be negative.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

costo_total = precio * cantidad

print("\n===== PRODUCT INFORMATION =====")
print(f"Product: {nombre} | Price: {precio} | Quantity: {cantidad} | Total: {costo_total}")
