class ServicioNoDisponible(Exception):
    """Excepción lanzada cuando un proveedor externo no responde."""
    pass


class Solicitud:
    def __init__(self, numero, documento, estado="Borrador"):
        self.numero = numero
        self.documento = documento
        self.estado = estado
        self.motivoRechazo = None


class Consulta:
    def __init__(self, numero_solicitud, fecha, resultado):
        self.numero_solicitud = numero_solicitud
        self.fecha = fecha
        self.resultado = resultado


class RegistroConsultas:
    def __init__(self):
        self.consultas = []

    def guardar(self, consulta):
        self.consultas.append(consulta)


class ConsultorListas:
    def __init__(self, proveedor):
        self.proveedor = proveedor

    def consultar(self, documento):
        return self.proveedor.buscar(documento)


class Notificador:
    def __init__(self, proveedor):
        self.proveedor = proveedor
        self.pendientes = []

    def notificarDecision(self, solicitud, decision):
        try:
            self.proveedor.enviar("cliente@ejemplo.com", f"Decisión: {decision}")
        except ServicioNoDisponible:
            self.pendientes.append(solicitud.numero)


class VerificacionListas:
    def __init__(self, consultor, registro, notificador):
        self.consultor = consultor
        self.registro = registro
        self.notificador = notificador

    def verificar(self, solicitud, ahora):
        coincidencias = self.consultor.consultar(solicitud.documento)

        if coincidencias is None:
            solicitud.estado = "En revisión manual"
            resultado = "sin respuesta"
        elif len(coincidencias) >= 1:
            solicitud.estado = "Rechazada"
            solicitud.motivoRechazo = "Coincidencia en lista restrictiva"
            resultado = "coincide"
        else:
            solicitud.estado = "En evaluación"
            resultado = "sin coincidencia"

        # Se guarda la trazabilidad ANTES de notificar (falla segura CP26)
        self.registro.guardar(Consulta(solicitud.numero, ahora, resultado))
        self.notificador.notificarDecision(solicitud, solicitud.estado)