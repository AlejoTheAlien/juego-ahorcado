"""Capa de presentación: interfaz de consola del Ahorcado."""
from datos import obtener_palabra
from logica import Ahorcado

MENSAJES = {
    "repetida": "Ya usaste esa letra (no pierdes intento).",
    "acierto": "¡Bien! La letra está en la palabra.",
    "fallo": "Esa letra no está en la palabra.",
}


def jugar():
    juego = Ahorcado(obtener_palabra())
    print("=== JUEGO DEL AHORCADO ===")
    while not juego.terminado():
        print(f"\nPalabra: {juego.palabra_oculta()}   Intentos: {juego.intentos}")
        letra = input("Ingresa una letra: ").strip()
        if len(letra) != 1 or not letra.isalpha():
            print("Ingresa una sola letra válida.")
            continue
        print(MENSAJES[juego.probar_letra(letra)])
    if juego.gano():
        print(f"\n¡Ganaste! La palabra era: {juego.palabra}")
    else:
        print(f"\nPerdiste. La palabra era: {juego.palabra}")


if __name__ == "__main__":
    jugar()
