import pytest
from sistema import Sistema, TiempoAgotado

def _cp29(ingenuo):
    # Preparación: sistema integrado; el servicio de listas
    # está en su ambiente de pruebas y no responde
    app = Sistema(listas="sin respuesta", ingenuo=ingenuo)
    cliente = app.cliente_nuevo(documento="1088000001")  # KYC validado (RF01)
    ctl = app.controladorSolicitarCredito(cliente)
    # Llamada: el caso de uso, sin pantalla
    resultado = ctl.iniciarSolicitud()
    # Aserciones en todo el sistema
    solicitud = app.registro.buscar(resultado.numero)
    assert solicitud.estado == "En revisión manual"
    assert app.evaluacion_de(solicitud) is None
    assert app.consultas_de(solicitud)[-1].resultado == "sin respuesta"
    assert solicitud.numero in app.pendientes_cumplimiento
 
def test_cp29_sin_respuesta_va_a_revision_manual():
    _cp29(ingenuo=False)
 
def test_cp29_variante_con_defecto_falla():
    # El controlador toma 'sin respuesta' como 'sin coincidencia'
    with pytest.raises(AssertionError):
        _cp29(ingenuo=True)

class ProveedorMixto:
    """Ambiente de pruebas: 1 de cada 20 no responde, 1 de cada 33 coincide."""
    def __init__(self): self.n = 0
    def buscar(self, documento):
        self.n += 1
        if self.n % 20 == 0: raise TiempoAgotado()
        return ["Lista de ejemplo"] if self.n % 33 == 0 else []
 
def corre(cantidad):
    app = Sistema(listas="sin coincidencia")
    app.proveedor = ProveedorMixto()
    for i in range(cantidad):
        cliente = app.cliente_nuevo(str(1088000000 + i))
        app.controladorSolicitarCredito(cliente).iniciarSolicitud()
    return app
 
def revisa(app, cantidad):
    assert len(app.solicitudes) == cantidad            # no se pierde ninguna
    assert all(len(app.consultas_de(s)) == 1 for s in app.solicitudes.values())
    estados = [s.estado for s in app.solicitudes.values()]
    assert estados.count("En revisión manual") == cantidad // 20
    # ninguna avanza a evaluación sin una consulta "sin coincidencia"
    assert all(app.consultas_de(s)[0].resultado == "sin coincidencia"
               for s in app.solicitudes.values() if s.estado == "En evaluación") 
 
def test_cp34_carga_500():     revisa(corre(500), 500)
def test_cp35_esfuerzo_1000(): revisa(corre(1000), 1000)