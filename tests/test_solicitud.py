from datetime import datetime
from solicitud import Solicitud, TiempoAgotado
import pytest
 
# Objetos simulados: reemplazan al servicio real de listas
class ListasConCoincidencia:
    def consultar(self, documento):
        return ["Lista de ejemplo"]
 
class ListasQueNoResponden:
    def consultar(self, documento):
        raise TiempoAgotado()
 
def test_cp11_coincidencia_rechaza_la_solicitud_con_motivo():
    # Preparación
    solicitud = Solicitud(numero=101, documento="1088000001")
    ahora = datetime(2027, 3, 10, 9, 30)
    # Llamada
    solicitud.consultarListas(ListasConCoincidencia(), ahora=ahora)
    # Aserción
    assert solicitud.estado == "Rechazada"
    assert solicitud.motivoRechazo == "Coincidencia en lista restrictiva"
 
def test_cp12_listas_sin_respuesta_van_a_revision_manual():
    # Preparación
    solicitud = Solicitud(numero=102, documento="1088000002")
    ahora = datetime(2027, 3, 10, 9, 30)
    # Llamada
    solicitud.consultarListas(ListasQueNoResponden(), ahora=ahora)
    # Aserción
    assert solicitud.estado == "En revisión manual"

AHORA = datetime(2027, 3, 10, 9, 30)
 
class ConsultorSimulado:
    """Simulado (externo): devuelve la respuesta indicada o no responde."""
    def __init__(self, respuesta):
        self.respuesta, self.llamadas = respuesta, 0
 
    def consultar(self, documento):
        self.llamadas += 1
        if self.respuesta == "tiempo agotado":
            raise TiempoAgotado()
        return self.respuesta   # lista de coincidencias, o None
  
CASOS = [
    # estado inicial, respuesta del proveedor, estado esperado
    pytest.param("Borrador", [], "En evaluación",
                 id="CP10-P1-sin-coincidencias"),
    pytest.param("Borrador", ["A", "B", "C"], "Rechazada",
                 id="CP11-P2-varias-coincidencias"),
    pytest.param("Borrador", "tiempo agotado", "En revisión manual",
                 id="CP12-P3-sin-respuesta"),
    pytest.param("Borrador", None, "En revisión manual",
                 id="CP13-P4-respuesta-vacia"),
    pytest.param("Aprobada", [], "Aprobada",
                 id="CP16-P6-ya-decidida"),
    pytest.param("Borrador", ["Lista A"], "Rechazada",
                 id="CP17-borde-una-coincidencia"),
]
 
@pytest.mark.parametrize("estado, respuesta, esperado", CASOS)
def test_consultar_listas_estado_final(estado, respuesta, esperado):
    solicitud = Solicitud(numero=101, documento="1088000001", estado=estado)
    solicitud.consultarListas(ConsultorSimulado(respuesta), ahora=AHORA)
    assert solicitud.estado == esperado
  
def test_cp15_sin_documento_no_se_consulta():
    consultor = ConsultorSimulado([])
    solicitud = Solicitud(numero=102, documento="")
    with pytest.raises(ValueError):
        solicitud.consultarListas(consultor, ahora=AHORA)
    assert consultor.llamadas == 0 and solicitud.estado == "Borrador"
  
def test_cp18_repetir_la_misma_entrada_no_cambia_el_resultado():
    solicitud = Solicitud(numero=103, documento="1088000003")
    consultor = ConsultorSimulado(["Lista A"])
    solicitud.consultarListas(consultor, ahora=AHORA)
    solicitud.consultarListas(consultor, ahora=AHORA)
    assert solicitud.estado == "Rechazada"
    assert solicitud.motivoRechazo == "Coincidencia en lista restrictiva"

class Consultor:
    def __init__(self, respuesta=None, falla=False):
        self.respuesta = respuesta
        self.falla = falla

    def consultar(self, documento):
        if self.falla:
            raise TiempoAgotado()
        return self.respuesta


def va(documento="1088000001", estado="Borrador", consultor=None):
    if consultor is None:
        consultor = Consultor([])
    solicitud = Solicitud(numero=301, documento=documento, estado=estado)
    solicitud.consultarListas(consultor, ahora=datetime(2027, 3, 10, 9, 30))
    return solicitud

def test_c1_cp10_sin_coincidencia():    assert va().estado == "En evaluación"
def test_c2_cp15_sin_documento():
    with pytest.raises(ValueError): va(documento="")
def test_c3_cp16_ya_decidida():         assert va(estado="Aprobada").estado == "Aprobada"
def test_c4_cp13_respuesta_invalida():  assert va(consultor=Consultor(None)).estado == "En revisión manual"
def test_c5_cp12_sin_respuesta():       assert va(consultor=Consultor(falla=True)).estado == "En revisión manual"
def test_c6_cp11_coincidencia():
    s = va(consultor=Consultor(["Lista"]))
    assert (s.estado, s.motivoRechazo) == ("Rechazada", "Coincidencia en lista restrictiva")
