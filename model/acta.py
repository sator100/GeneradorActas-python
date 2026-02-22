# model/acta.py

class ActaReunion:
    def __init__(self, fecha, hora_inicio, hora_fin, lugar, modalidad, logo_path,ordenDia, discusion, pendiente, tarea, asistente):
        self.fecha = fecha
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.lugar = lugar
        self.modalidad = modalidad
        self.logo_path = logo_path
        self.ordenDia = ordenDia
        self.discusion = discusion
        self.pendiente = pendiente
        self.tarea= tarea
        self.asistente = asistente
