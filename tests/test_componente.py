from datetime import datetime
from componente import (Solicitud, VerificacionListas, ConsultorListas,
                        RegistroConsultas, Notificador, ServicioNoDisponible)
 
class ProveedorCorreoCaido:
    """Simulado (externo): el proveedor de correo no responde."""
    def enviar(self, correo, texto):
        raise ServicioNoDisponible()
 
class ListasConCoincidencia:
    """Simulado (externo): el proveedor de listas devuelve una coincidencia."""
    def buscar(self, documento):
        return ["Lista de ejemplo"]
 
def test_cp26_decision_queda_aunque_falle_el_correo():
    # Preparación: las clases del componente son REALES
    notificador = Notificador(proveedor=ProveedorCorreoCaido())
    registro = RegistroConsultas()
    consultor = ConsultorListas(proveedor=ListasConCoincidencia())
    verificacion = VerificacionListas(consultor, registro, notificador)
    solicitud = Solicitud(numero=201, documento="1088000001")
    ahora = datetime(2027, 3, 10, 9, 30)
    # Llamada: solo a la interfaz del componente
    verificacion.verificar(solicitud, ahora)
    # Aserciones: el efecto en las clases del componente
    assert solicitud.estado == "Rechazada"
    assert solicitud.motivoRechazo == "Coincidencia en lista restrictiva"
    assert registro.consultas[0].resultado == "coincide"
    assert solicitud.numero in notificador.pendientes
