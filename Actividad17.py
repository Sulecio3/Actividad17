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
