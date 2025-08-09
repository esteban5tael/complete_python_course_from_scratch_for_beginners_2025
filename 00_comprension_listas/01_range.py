
def show_range_examples() -> None:
    """
    Muestra ejemplos de uso de la función range en Python.
    Imprime diferentes rangos y explica cada caso.
    """
    print("Ejemplos de uso de range():\n")  # Explica la acción principal

    nums = range(2, 5)
    print(f"Tipo de nums: {type(nums)}")  # Explica el tipo de objeto
    print(f"Rango de 2 a 5: {list(nums)}")  # Muestra el rango convertido a lista

    nums = range(5)
    print(f"Rango de 0 a 4: {list(nums)}")  # Muestra el rango desde 0

    my_list = list(range(2, 8))
    print(f"Lista de 2 a 7: {my_list}")  # Muestra la lista generada

    nums = range(10)
    print("Números del 0 al 9 en una sola línea:")
    for num in nums:
        print(num, end=" ")
    print()  # Salto de línea

    print("Números del 10 al 19:")
    for num in range(10, 20):
        print(f"Num: {num}")
    print("-------------------")

    print("Números del 10 al 19, saltando de 3 en 3:")
    for num in range(10, 20, 3):
        print(f"Num: {num}")
    print("-------------------")

    print("Números negativos del -20 al -2, saltando de 2 en 2:")
    for num in range(-20, -2, 2):
        print(f"Num: {num}")
    print("-------------------")

    print("Números del 20 al 3 en orden descendente:")
    for num in range(20, 2, -1):
        print(f"Num: {num}")
    print("-------------------")

    print("Acción repetida 5 veces:")
    for _ in range(5):
        print("hacer 5 veces algo")


if __name__ == "__main__":
    show_range_examples()

nums=range(2, 5)
print(type(nums))
print(nums)
nums=range( 5)
print(nums)
my_list=list(range(2,8))
print(my_list)

nums=range(10)

for num in nums:
    print(num, end=" ")

for num in range(10, 20):
    print(f"Num: {num}")
print("-------------------")

for num in range(10, 20, 3):
    print(f"Num: {num}")
print("-------------------")

for num in range(-20, -2, 2):
    print(f"Num: {num}")
print("-------------------")

for num in range(20, 2, -1):
    print(f"Num: {num}")
print("-------------------")


for _ in range(5):
    print("hacer 5 veces algo")