"""Controles negativos sin red ni cambios en los archivos."""
import copy
import json
import unittest
from base import alcance
from capturar import LIBRO
from verificar import comprobar

class Pruebas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trazas = [json.loads(s) for s in LIBRO.read_text().splitlines()]
        cls.semillas = alcance()

    def rechazo(self, cambio):
        filas = copy.deepcopy(self.trazas)
        cambio(filas)
        with self.assertRaises(AssertionError):
            comprobar(filas, self.semillas)

    def test_omision(self):
        self.rechazo(lambda f:f.pop())

    def test_repeticion(self):
        self.rechazo(lambda f:f.append(f[-1]))

    def test_429_no_es_cero(self):
        self.rechazo(lambda f:next(t for t in f if not t['observadas']).update(http=429))

    def test_corte(self):
        self.rechazo(lambda f:f[0]['consulta'].update(filter='cites:W4405285128'))

    def test_sustitucion_capitulo_por_libro(self):
        self.rechazo(lambda f:next(t for t in f if t['semilla']=='W4381888338').update(semilla='W4381888725'))

    def test_cursor_roto(self):
        self.rechazo(lambda f:next(t for t in f if t['pagina']==2).update(cursor_entrada_sha256='0'*64))

    def test_terminal_prematuro(self):
        self.rechazo(lambda f:next(t for t in f if t['pagina']==2).update(estado='terminal',cursor_salida_sha256=None))

    def test_total(self):
        self.rechazo(lambda f:f[0].update(declaradas=2))

    def test_huella(self):
        self.rechazo(lambda f:f[0].update(sha256_proyeccion='0'*64))

    def test_incompleta(self):
        self.rechazo(lambda f:f[0].update(incompleta=True))

if __name__=='__main__':
    unittest.main()
