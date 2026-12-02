from datetime import datetime


class TiempoAgotado(Exception):
    pass


class _ProveedorPorDefecto:
    def __init__(self, modo):
        self.modo = modo

    def buscar(self, documento):
        if self.modo == "sin respuesta":
            raise TiempoAgotado()
        if self.modo == "coincidencia":
            return ["Lista de ejemplo"]
        return []


class _SolicitudSistema:
    def __init__(self, numero, documento):
        self.numero = numero
        self.documento = documento
        self.estado = "Borrador"
        self.motivoRechazo = None


class _ConsultaRegistro:
    def __init__(self, fecha, resultado):
        self.fecha = fecha
        self.resultado = resultado


class _RegistroSolicitudes:
    def __init__(self, solicitudes):
        self._solicitudes = solicitudes

    def buscar(self, numero):
        return self._solicitudes.get(numero)


class _ControladorSolicitarCredito:
    def __init__(self, sistema, cliente):
        self.sistema = sistema
        self.cliente = cliente

    def iniciarSolicitud(self):
        return self.sistema._procesar_solicitud(self.cliente)


class Sistema:
    def __init__(self, listas="sin coincidencia", ingenuo=False):
        self.ingenuo = ingenuo
        self.proveedor = _ProveedorPorDefecto(listas)
        self.solicitudes = {}
        self.registro = _RegistroSolicitudes(self.solicitudes)
        self._evaluaciones = {}
        self._consultas = {}
        self.pendientes_cumplimiento = []
        self._seq = 1000

    def cliente_nuevo(self, documento):
        return {"documento": documento, "kyc_validado": True}

    def controladorSolicitarCredito(self, cliente):
        return _ControladorSolicitarCredito(self, cliente)

    def _procesar_solicitud(self, cliente):
        self._seq += 1
        solicitud = _SolicitudSistema(self._seq, cliente["documento"])
        self.solicitudes[solicitud.numero] = solicitud

        try:
            coincidencias = self.proveedor.buscar(solicitud.documento)
        except TiempoAgotado:
            coincidencias = [] if self.ingenuo else None

        if coincidencias is None:
            solicitud.estado = "En revisión manual"
            resultado = "sin respuesta"
            self.pendientes_cumplimiento.append(solicitud.numero)
        elif len(coincidencias) >= 1:
            solicitud.estado = "Rechazada"
            solicitud.motivoRechazo = "Coincidencia en lista restrictiva"
            resultado = "coincide"
        else:
            solicitud.estado = "En evaluación"
            resultado = "sin coincidencia"
            self._evaluaciones[solicitud.numero] = {"cupo": 1000000}

        self._consultas.setdefault(solicitud.numero, []).append(
            _ConsultaRegistro(datetime.now(), resultado)
        )
        return solicitud

    def evaluacion_de(self, solicitud):
        return self._evaluaciones.get(solicitud.numero)

    def consultas_de(self, solicitud):
        return self._consultas.get(solicitud.numero, [])