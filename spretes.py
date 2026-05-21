import sys

# --- PASO 1: Objetos Inmutables y Referencias ---
print("--- PASO 1: OBJETOS INMUTABLES ---")

# Se crea un objeto de tipo entero (int) con valor 42 en el Heap.
# La variable 'x' se almacena en el Stack y guarda la dirección de memoria de ese objeto.
x = 42  

# 'y' se crea en el Stack y copia exactamente la misma dirección de memoria que tiene 'x'.
# Ambos apuntan ahora al mismo y único objeto 42 en el Heap (aliasing).
y = x   

# id() expone la dirección de memoria. Comprobamos que ambas variables apuntan a la misma dirección.
print(f"Dirección de x: {id(x)}")
print(f"Dirección de y: {id(y)}")
# El operador 'is' evalúa si las identidades (direcciones de memoria) son idénticas. Retorna True.
print(f"¿x e y apuntan al mismo objeto?: {x is y}\n")

print("--- Modificando x (Inmutabilidad) ---")
# Como los enteros son inmutables, Python no altera el objeto 42.
# En su lugar, calcula 42 + 1 = 43, crea un NUEVO objeto entero con valor 43 en otra dirección del Heap,
# y actualiza la referencia de 'x' en el Stack para que apunte a este nuevo objeto.
x = x + 1  

# 'x' ahora muestra 43 y una nueva dirección de memoria.
print(f"Nuevo valor de x: {x} -> Nueva Dirección: {id(x)}")
# 'y' permanece inalterado apuntando al objeto original 42 en su dirección inicial.
print(f"Valor de y: {y} -> Dirección Original: {id(y)}")
print(f"¿Siguen apuntando al mismo objeto?: {x is y}\n")


# --- PASO 2: Objetos Mutables ---
print("--- PASO 2: OBJETOS MUTABLES ---")

# Se asigna espacio en el Heap para un objeto de tipo lista con tres elementos.
# La variable 'lista_a' en el Stack guarda la dirección de este objeto contenedor.
lista_a = [1, 2, 3]  

# 'lista_b' copia la dirección de memoria de 'lista_a'. No se duplica la lista en memoria.
lista_b = lista_a    

# Verificamos que ambas variables apuntan exactamente al mismo espacio en la memoria Heap.
print(f"Dirección de lista_a: {id(lista_a)}")
print(f"Dirección de lista_b: {id(lista_b)}")
print(f"¿Apuntan al mismo objeto en memoria?: {lista_a is lista_b}\n")

print("--- Modificando lista_a (Mutabilidad) ---")
# Las listas son mutables. El método .append() modifica el estado interno de la lista existente.
# No se crea un objeto nuevo; la dirección de memoria del contenedor se mantiene idéntica.
lista_a.append(4)  

# Al imprimir 'lista_b', vemos reflejado el cambio [1, 2, 3, 4] porque comparte el objeto con 'lista_a'.
print(f"Contenido de lista_a: {lista_a}")
print(f"Contenido de lista_b: {lista_b}")
# Confirmamos que las direcciones de memoria siguen siendo exactamente las mismas que antes.
print(f"Dirección post-mutación lista_a: {id(lista_a)}")
print(f"Dirección post-mutación lista_b: {id(lista_b)}\n")


# --- PASO 3: Conteo de Referencias (Gestión de Memoria) ---
print("--- PASO 3: CONTEO DE REFERENCIAS ---")

# Se crea un nuevo objeto lista en el Heap. Su contador de referencias (Reference Count) inicia en 1.
mi_objeto = [9, 9, 9]  

# sys.getrefcount() inspecciona el contador de referencias del objeto apuntado por la variable.
# IMPORTANTE: sys.getrefcount() crea una referencia temporal interna al ser invocado, 
# por lo que el valor devuelto siempre es exactamente 1 unidad mayor que el conteo real en tu código.
print(f"Conteo de referencias real (esperado 1): {sys.getrefcount(mi_objeto) - 1}")

# Creamos una nueva variable 'otra_ref' que apunta al mismo objeto. El conteo de referencias sube a 2.
otra_ref = mi_objeto  
print(f"Conteo tras añadir 'otra_ref' (esperado 2): {sys.getrefcount(mi_objeto) - 1}")

# Eliminamos la variable 'otra_ref' del Stack mediante la palabra clave 'del'.
# Esto decrementa el contador de referencias del objeto en el Heap (vuelve a ser 1).
del otra_ref  
print(f"Conteo tras eliminar 'otra_ref' (esperado 1): {sys.getrefcount(mi_objeto) - 1}")