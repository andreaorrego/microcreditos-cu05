class TiempoAgotado(Exception):
    """Excepción lanzada cuando el proveedor de listas no responde a tiempo."""
    pass


class Solicitud:
    def __init__(self, numero, documento, estado="Borrador"):
        self.numero = numero
        self.documento = documento
        self.estado = estado
        self.motivoRechazo = None
        self.fechaConsulta = None
        self.resultadoConsulta = None

    def consultarListas(self, consultor, ahora):
        if not self.documento:
            raise ValueError("Sin documento validado")
        if self.estado != "Borrador":
            return

        try:
            coincidencias = consultor.consultar(self.documento)
        except TiempoAgotado:
            coincidencias = None

        self.fechaConsulta = ahora

        if coincidencias is None:
            self.estado = "En revisión manual"
            self.resultadoConsulta = "sin respuesta"
        elif len(coincidencias) >= 1:
            self.estado = "Rechazada"
            self.motivoRechazo = "Coincidencia en lista restrictiva"
            self.resultadoConsulta = "coincide"
        else:
            self.estado = "En evaluación"
            self.resultadoConsulta = "sin coincidencia"