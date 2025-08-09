numbers: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]  # Definimos la lista de números del 1 al 20
pairs = [num for num in numbers if num % 2 == 0]  # Filtrar números pares

def get_animals_upper(animals: list[str]) -> list[str]:
    """
    Convierte todos los nombres de animales a mayúsculas.
    Args:
        animals (list[str]): Lista de nombres de animales en español.
    Returns:
        list[str]: Lista de nombres en mayúsculas.
    """
    # Usamos list comprehension para transformar cada animal a mayúsculas
    return [animal.upper() for animal in animals]

# Lista de animales en español
animals = [
    "perro",     # Animal doméstico, muy común como mascota
    "gato",      # Animal doméstico, independiente y curioso
    "conejo",    # Animal pequeño, orejas largas
    "caballo",   # Animal grande, usado para montar y trabajar
    "vaca",      # Animal de granja, produce leche
    "oveja",     # Animal de granja, produce lana
    "cabra",     # Animal de granja, muy resistente
    "león",      # Animal salvaje, conocido como el rey de la selva
    "tigre",     # Animal salvaje, felino muy fuerte
    "elefante"   # Animal salvaje, el más grande de tierra
]

# Mostrar animales en mayúsculas con mensaje descriptivo
print("Animales en mayúsculas (procesados):")  # Explica el resultado obtenido
animals_upper = get_animals_upper(animals)
for animal in animals_upper:
    print(f"- {animal}")

# Lista de números del 1 al 20 escrita "en duro" (hardcoded)
numbers: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
# Este bloque contiene explícitamente los números del 1 al 20

def get_even_numbers(numbers: list[int]) -> list[int]:
    """
    Filtra los números pares de una lista de enteros.
    Args:
        numbers (list[int]): Lista de números enteros.
    Returns:
        list[int]: Lista de números pares.
    """
    # Usamos list comprehension para obtener solo los pares
    return [num for num in numbers if num % 2 == 0]

# Mostrar los números pares con mensaje descriptivo
print("Números pares encontrados en la lista:")  # Explica el resultado obtenido
pairs = get_even_numbers(numbers)
print(pairs)  # Muestra el resultado final