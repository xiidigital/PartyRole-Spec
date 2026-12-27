"""Controles negativos de las evidencias, sin red."""
import copy,json,unittest
from base import alcance,NUEVA
from capturar import LIBRO,saliente
from verificar import comprobar

class Pruebas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ws=alcance()[0]
        cls.ts=list(map(json.loads,LIBRO.read_text().splitlines()))
    def rechazar(self,cambio):
        filas=copy.deepcopy(self.ts)
        cambio(filas)
        with self.assertRaises(AssertionError):comprobar(filas,self.ws)
    def test_omision(self):self.rechazar(lambda f:f.pop())
    def test_repeticion(self):self.rechazar(lambda f:f.append(f[0]))
    def test_429(self):self.rechazar(lambda f:f[0].update(http=429))
    def test_archivada(self):self.rechazar(lambda f:f[2].update(w='W1972567977'))
    def test_bloqueada(self):self.rechazar(lambda f:f[3].update(w='W50216991'))
    def test_no_transferir(self):self.rechazar(lambda f:f[1].update(w='W3096623759'))
    def test_corte(self):self.rechazar(lambda f:f[1]['consulta'].update(filter='cites:'+NUEVA))
    def test_cursor(self):self.rechazar(lambda f:f[1].update(salida='a'*64))
    def test_recuento(self):self.rechazar(lambda f:f[0].update(observadas=0))
    def test_huella(self):self.rechazar(lambda f:f[0].update(sha256_proyeccion='0'*64))
    def test_identidad(self):
        self.assertEqual(saliente(dict(id='W3096623759',referenced_works=[]),NUEVA)['estado'],'W_DISCORDANTE')
    def test_ausente(self):
        r=saliente(dict(id=NUEVA),NUEVA)
        self.assertEqual(r['estado'],'AUSENTE')
        self.assertIsNone(r['destinos'])
    def test_vacia(self):
        r=saliente(dict(id=NUEVA,referenced_works=[]),NUEVA)
        self.assertEqual(r['estado'],'LISTA_VACIA')
        self.assertEqual(r['destinos'],[])
    def test_nulo(self):
        self.assertEqual(saliente(dict(id=NUEVA,referenced_works=None),NUEVA)['estado'],'CAMPO_INVALIDO')

if __name__=='__main__':unittest.main()
