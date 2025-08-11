class Playlist:
    def __init__(self):
        self.canciones = []

    def agregar_cancion(self, cancion):
        self.canciones.append(cancion)

    def insertar_cancion(self, posicion, cancion):
        try:
            self.canciones.insert(posicion, cancion)
        except Exception as e:
            print("Error al insertar la canciom: ", e)

    def eliminar_cancion(self, cancion):
        try:
            self.canciones.remove(cancion)
        except ValueError:
            print("La cancion no está en la lista.")

    def ordenar_canciones(self):
        try:
            self.canciones.sort()
        except Exception as e:
            print("Error al ordenar las canciones: ", e)

    def buscar_cancion(self, cancion):
        try:
            return self.canciones.index(cancion)
        except ValueError:
            print("La cancion no está en la lista.")

    def limpiar_playlist(self):
        self.canciones.clear()
        print("La playlist ahora esta vacia.")

    def mostrar_playlist(self):
        if self.canciones:
            print("\nPlaylist:")
            indice = 0
            for c in self.canciones:
                print(f"{indice}. {c}")
                indice += 1
        else:
            print("La playlist esta vacía, añadele algunas canciones :).")

playlist = Playlist()
while True:
    print("\n----------- MENU ------------")
    print("1. Agregar cancion")
    print("2. Insertar canción")
    print("3. Eliminar canción por nombre")
    print("4. Ordenar playlist")
    print("5. Buscar canción")
    print("6. Limpiar playlist")
    print("7. Mostrar playlist")
    print("8. Salir")

    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("Por favor ingrese un numero valido.")
        continue

    match opcion:
        case 1:
            cancion = input("Ingrese el nombre de la cancion: ")
            playlist.agregar_cancion(cancion)

        case 2:
            try:
                pos = int(input("Posición: "))
                cancion = input("Ingrese el nombre de la canción: ")
                playlist.insertar_cancion(pos, cancion)
            except ValueError:
                print("Posición no valida.")

        case 3:
            cancion = input("Ingrese el nombre de la cancion a eliminar: ")
            playlist.eliminar_cancion(cancion)

        case 4:
            playlist.ordenar_canciones()

        case 5:
            cancion = input("Ingrese el nombre de la cancion a buscar: ")
            pos = playlist.buscar_cancion(cancion)
            print(f"'{cancion}' encontrada en la posicion {pos}.")

        case 6:
            playlist.limpiar_playlist()

        case 7:
            playlist.mostrar_playlist()

        case 8:
            print("Saliendo del programa...")
            break

        case _:
            print("Opción no valida, intente nuevamente.")