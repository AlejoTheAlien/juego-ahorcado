"""Capa de datos: origen de las palabras del juego."""
import random

PALABRAS = ["python", "teclado", "programa", "variable", "funcion",
            "diagrama", "software", "algoritmo", "repositorio", "arquitectura"]


def obtener_palabra():
    """Devuelve una palabra secreta al azar."""
    return random.choice(PALABRAS)
