"""Capa de lógica: reglas del Juego del Ahorcado.

Reglas:
- Cada fallo resta un intento.
- Una letra repetida NO cuenta como error nuevo.
- El juego termina al adivinar la palabra o quedarse sin intentos.
"""


class Ahorcado:
    def __init__(self, palabra, intentos=6):
        self.palabra = palabra.lower()
        self.intentos = intentos
        self.letras_usadas = set()

    def probar_letra(self, letra):
        """Procesa una letra. Retorna 'repetida', 'acierto' o 'fallo'."""
        letra = letra.lower()
        if letra in self.letras_usadas:
            return "repetida"
        self.letras_usadas.add(letra)
        if letra in self.palabra:
            return "acierto"
        self.intentos -= 1
        return "fallo"

    def palabra_oculta(self):
        return " ".join(l if l in self.letras_usadas else "_" for l in self.palabra)

    def gano(self):
        return all(l in self.letras_usadas for l in self.palabra)

    def perdio(self):
        return self.intentos <= 0

    def terminado(self):
        return self.gano() or self.perdio()
