import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from logica import Ahorcado


class TestAhorcado(unittest.TestCase):
    def test_acierto(self):
        j = Ahorcado("sol")
        self.assertEqual(j.probar_letra("s"), "acierto")
        self.assertEqual(j.intentos, 6)

    def test_fallo_resta_intento(self):
        j = Ahorcado("sol")
        self.assertEqual(j.probar_letra("z"), "fallo")
        self.assertEqual(j.intentos, 5)

    def test_repetida_no_resta(self):
        j = Ahorcado("sol")
        j.probar_letra("z")
        self.assertEqual(j.probar_letra("z"), "repetida")
        self.assertEqual(j.intentos, 5)

    def test_gana(self):
        j = Ahorcado("sol")
        for l in "sol":
            j.probar_letra(l)
        self.assertTrue(j.gano())

    def test_pierde(self):
        j = Ahorcado("sol", intentos=2)
        j.probar_letra("x"); j.probar_letra("y")
        self.assertTrue(j.perdio())


if __name__ == "__main__":
    unittest.main()
