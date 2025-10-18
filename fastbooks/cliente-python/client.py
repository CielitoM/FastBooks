import requests

BASE_URL = "http://localhost:8100/api"

# -------------------- Libros --------------------
def listar_libros():
    r = requests.get(f"{BASE_URL}/libros")
    if r.ok:
        for libro in r.json():
            estado = "Prestado" if libro["prestado"] else "Disponible"
            print(f'ID: {libro["id"]}, Título: {libro["titulo"]}, Autor: {libro["autor"]}, Estado: {estado}')
    else:
        print("Error al obtener libros")

def consultar_libro(id):
    r = requests.get(f"{BASE_URL}/libros/{id}")
    if r.ok:
        libro = r.json()
        estado = "Prestado" if libro["prestado"] else "Disponible"
        print(f'ID: {libro["id"]}, Título: {libro["titulo"]}, Autor: {libro["autor"]}, Estado: {estado}')
    else:
        print("Error al consultar libro:", r.text)

def crear_libro(titulo, autor):
    r = requests.post(f"{BASE_URL}/libros", json={"titulo": titulo, "autor": autor, "prestado": False})
    if r.ok:
        print("Libro creado:", r.json())
    else:
        print("Error al crear libro:", r.text)

def actualizar_libro(id, titulo, autor, prestado):
    r = requests.put(f"{BASE_URL}/libros/{id}", json={"titulo": titulo, "autor": autor, "prestado": prestado})
    if r.ok:
        print("Libro actualizado:", r.json())
    else:
        print("Error al actualizar libro:", r.text)

def eliminar_libro(id):
    r = requests.delete(f"{BASE_URL}/libros/{id}")
    if r.ok:
        print("Libro eliminado")
    else:
        print("Error al eliminar libro:", r.text)

# -------------------- Usuarios --------------------
def listar_usuarios():
    r = requests.get(f"{BASE_URL}/usuarios")
    if r.ok:
        for u in r.json():
            print(f'ID: {u["id"]}, Nombre: {u["nombre"]}, Email: {u["email"]}')
    else:
        print("Error al obtener usuarios")

def consultar_usuario(id):
    r = requests.get(f"{BASE_URL}/usuarios/{id}")
    if r.ok:
        u = r.json()
        print(f'ID: {u["id"]}, Nombre: {u["nombre"]}, Email: {u["email"]}')
    else:
        print("Error al consultar usuario:", r.text)

def crear_usuario(nombre, email):
    r = requests.post(f"{BASE_URL}/usuarios", json={"nombre": nombre, "email": email})
    if r.ok:
        print("Usuario creado:", r.json())
    else:
        print("Error al crear usuario:", r.text)

def actualizar_usuario(id, nombre, email):
    r = requests.put(f"{BASE_URL}/usuarios/{id}", json={"nombre": nombre, "email": email})
    if r.ok:
        print("Usuario actualizado:", r.json())
    else:
        print("Error al actualizar usuario:", r.text)

def eliminar_usuario(id):
    r = requests.delete(f"{BASE_URL}/usuarios/{id}")
    if r.ok:
        print("Usuario eliminado")
    else:
        print("Error al eliminar usuario:", r.text)

# -------------------- Préstamos --------------------
def listar_prestamos():
    r = requests.get(f"{BASE_URL}/prestamos")
    if r.ok:
        for p in r.json():
            libro = p["libro"]["titulo"]
            usuario = p["usuario"]["nombre"]
            devolucion = p["fechaDevolucion"] or "No devuelto"
            print(f'ID: {p["id"]}, Libro: {libro}, Usuario: {usuario}, Devolución: {devolucion}')
    else:
        print("Error al obtener préstamos")

def consultar_prestamo(id):
    r = requests.get(f"{BASE_URL}/prestamos/{id}")
    if r.ok:
        p = r.json()
        libro = p["libro"]["titulo"]
        usuario = p["usuario"]["nombre"]
        devolucion = p["fechaDevolucion"] or "No devuelto"
        print(f'ID: {p["id"]}, Libro: {libro}, Usuario: {usuario}, Fecha devolución: {devolucion}')
    else:
        print("Error al consultar préstamo:", r.text)

def crear_prestamo(id_libro, id_usuario):
    r = requests.post(f"{BASE_URL}/prestamos", json={"libro": {"id": id_libro}, "usuario": {"id": id_usuario}})
    if r.ok:
        print("Préstamo creado:", r.json())
    else:
        print("Error al crear préstamo:", r.text)

def devolver_prestamo(id):
    r = requests.put(f"{BASE_URL}/prestamos/{id}/devolver")
    if r.ok:
        print("Préstamo devuelto correctamente")
    else:
        print("Error al devolver préstamo:", r.text)

def eliminar_prestamo(id):
    r = requests.delete(f"{BASE_URL}/prestamos/{id}")
    if r.ok:
        print("Préstamo eliminado")
    else:
        print("Error al eliminar préstamo:", r.text)

# -------------------- Menú Interactivo --------------------
def menu():
    while True:
        print("\n--- Menú Fastbooks ---")
        print("1. Listar libros")
        print("2. Consultar libro por ID")
        print("3. Crear libro")
        print("4. Actualizar libro")
        print("5. Eliminar libro")
        print("6. Listar usuarios")
        print("7. Consultar usuario por ID")
        print("8. Crear usuario")
        print("9. Actualizar usuario")
        print("10. Eliminar usuario")
        print("11. Listar préstamos")
        print("12. Consultar préstamo por ID")
        print("13. Crear préstamo")
        print("14. Devolver préstamo")
        print("15. Eliminar préstamo")
        print("16. Salir")
        
        opcion = input("Elegí una opción: ")
        
        if opcion == "1":
            listar_libros()
        elif opcion == "2":
            id_lib = int(input("ID libro: "))
            consultar_libro(id_lib)
        elif opcion == "3":
            t = input("Título: ")
            a = input("Autor: ")
            crear_libro(t, a)
        elif opcion == "4":
            id_lib = int(input("ID libro: "))
            t = input("Título: ")
            a = input("Autor: ")
            p = input("Prestado (True/False): ").lower() == "true"
            actualizar_libro(id_lib, t, a, p)
        elif opcion == "5":
            id_lib = int(input("ID libro: "))
            eliminar_libro(id_lib)
        elif opcion == "6":
            listar_usuarios()
        elif opcion == "7":
            id_u = int(input("ID usuario: "))
            consultar_usuario(id_u)
        elif opcion == "8":
            n = input("Nombre: ")
            e = input("Email: ")
            crear_usuario(n, e)
        elif opcion == "9":
            id_u = int(input("ID usuario: "))
            n = input("Nombre: ")
            e = input("Email: ")
            actualizar_usuario(id_u, n, e)
        elif opcion == "10":
            id_u = int(input("ID usuario: "))
            eliminar_usuario(id_u)
        elif opcion == "11":
            listar_prestamos()
        elif opcion == "12":
            id_p = int(input("ID préstamo: "))
            consultar_prestamo(id_p)
        elif opcion == "13":
            id_lib = int(input("ID libro: "))
            id_u = int(input("ID usuario: "))
            crear_prestamo(id_lib, id_u)
        elif opcion == "14":
            id_p = int(input("ID préstamo: "))
            devolver_prestamo(id_p)
        elif opcion == "15":
            id_p = int(input("ID préstamo: "))
            eliminar_prestamo(id_p)
        elif opcion == "16":
            break
        else:
            print("Opción inválida, volvé a intentar.")

if __name__ == "__main__":
    menu()
