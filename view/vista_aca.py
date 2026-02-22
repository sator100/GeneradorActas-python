# view/vista_acta.py

from tkinter import Tk, Label, Entry, Button, Listbox, END, Text, Frame, Canvas, Scrollbar, ttk
from tkcalendar import DateEntry

class VistaActa:

    def __init__(self):
        self.root = Tk()
        self.root.title("Exportador de Actas IEEE")
        self.root.state("zoomed")

        # Canvas + Scrollbar
        self.canvas = Canvas(self.root)
        self.scrollbar = Scrollbar(
            self.root,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Frame principal
        self.main_frame = Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.main_frame, anchor="nw")

        self.main_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind_all(
            "<MouseWheel>",
            lambda e: self.canvas.yview_scroll(
                int(-1 * (e.delta / 120)),
                "units"
            )
        )

        self._crear_formulario()

    def _crear_formulario(self):
        
        # =======================
        # FRAME INFO GENERAL
        # =======================
        frame_info = Frame(self.main_frame, padx=10, pady=10)
        frame_info.grid(row=0, column=0, sticky="w")

        horas = [f"{h:02d}:{m}" for h in range(24) for m in ("00", "15", "30", "45")]

        Label(frame_info, text="Fecha").grid(row=0, column=0)
        self.fecha_entry = DateEntry(
            frame_info,
            width=13,
            date_pattern="dd/mm/yyyy"
        )

        self.fecha_entry.grid(row=1, column=0, padx=5)
        

        Label(frame_info, text="Hora inicio").grid(row=0, column=1)

        self.hora_inicio_entry = ttk.Combobox(
            frame_info,
            values=horas,
            state="readonly",
            width=13
        )
        self.hora_inicio_entry.grid(row=1, column=1, padx=5)
        self.hora_inicio_entry.set("08:00")

        Label(frame_info, text="Hora fin").grid(row=0, column=2)

        self.hora_fin_entry = ttk.Combobox(
            frame_info,
            values=horas,
            state="readonly",
            width=13
        )
        self.hora_fin_entry.grid(row=1, column=2, padx=5)
        self.hora_fin_entry.set("10:00")

        Label(frame_info, text="Lugar").grid(row=2, column=0)
        self.lugar_entry = Entry(frame_info, width=15)
        self.lugar_entry.grid(row=3, column=0, padx=5)

        Label(frame_info, text="Modalidad").grid(row=2, column=1)
        
        self.modalidad = ttk.Combobox(
            frame_info,
            values=["Presencial", "Virtual", "Híbrido"],
            state="readonly",
            width=18
        )

        self.modalidad.grid(row=3, column=1, padx=5)
        self.modalidad.set("Presencial") 

        # =======================
        # FRAME ORDEN DEL DÍA
        # =======================
        frame_orden = Frame(self.main_frame, padx=10, pady=10)
        frame_orden.grid(row=1, column=0, sticky="w")

        # IZQUIERDA
        frame_orden_left = Frame(frame_orden)
        frame_orden_left.grid(row=0, column=0, padx=10)

        Label(frame_orden_left, text="Orden del día").pack(anchor="w")
        self.orden_entry = Entry(frame_orden_left, width=40)
        self.orden_entry.pack(pady=5)

        self.btn_agregar_orden = Button(frame_orden_left, text="Agregar punto")
        self.btn_agregar_orden.pack(anchor="w")

        # DERECHA
        frame_orden_right = Frame(frame_orden)
        frame_orden_right.grid(row=0, column=1, padx=10)

        Label(frame_orden_right, text="Puntos agregados").pack(anchor="w")
        self.lista_orden = Listbox(frame_orden_right, width=50, height=6)
        self.lista_orden.pack()

        # =======================
        # FRAME DISCUSIÓN
        # =======================
        frame_discusion = Frame(self.main_frame, padx=10, pady=10)
        frame_discusion.grid(row=2, column=0, sticky="w")

        # IZQUIERDA
        frame_disc_left = Frame(frame_discusion)
        frame_disc_left.grid(row=0, column=0, padx=10, sticky="n")

        Label(frame_disc_left, text="Discusión - Título").pack(anchor="w")

        self.discusion_titulo = Entry(frame_disc_left, width=40)
        self.discusion_titulo.pack(anchor="w", pady=5)

        self.btn_agregar_discusion = Button(
            frame_disc_left, text="Agregar discusión"
        )
        self.btn_agregar_discusion.pack(anchor="w", pady=5)

        # DERECHA
        frame_disc_right = Frame(frame_discusion)
        frame_disc_right.grid(row=0, column=1, padx=10, sticky="n")

        Label(frame_disc_right, text="Discusión - Descripción").pack(anchor="w")

        self.discusion_desc = Text(frame_disc_right, width=50, height=5)
        self.discusion_desc.pack(anchor="w")

        Label(frame_disc_right, text="Discusiones agregadas").pack(anchor="w", pady=5)

        self.lista_discusion = Listbox(frame_disc_right, width=50, height=5)
        self.lista_discusion.pack(anchor="w")

        # =======================
        # FRAME PENDIENTES
        # =======================
        frame_pendientes = Frame(self.main_frame, padx=10, pady=10)
        frame_pendientes.grid(row=3, column=0, sticky="w")

        # IZQUIERDA
        frame_pend_left = Frame(frame_pendientes)
        frame_pend_left.grid(row=0, column=0, padx=20, sticky="n")

        Label(frame_pend_left, text="Pendientes").pack(anchor="w")

        self.pendiente_entry = Entry(frame_pend_left, width=40)
        self.pendiente_entry.pack(anchor="w", pady=5)

        self.btn_agregar_pendiente = Button(
            frame_pend_left, text="Agregar pendiente"
        )
        self.btn_agregar_pendiente.pack(anchor="w", pady=5)

        # DERECHA
        frame_pend_right = Frame(frame_pendientes)
        frame_pend_right.grid(row=0, column=1, padx=20, sticky="n")

        Label(frame_pend_right, text="Pendientes agregados").pack(anchor="w")

        self.lista_pendientes = Listbox(
            frame_pend_right, width=50, height=5
        )
        self.lista_pendientes.pack(anchor="w")

        # =======================
        # FRAME TAREAS
        # =======================
        frame_tareas = Frame(self.main_frame, padx=10, pady=10)
        frame_tareas.grid(row=4, column=0, sticky="w")

        # IZQUIERDA
        frame_tarea_left = Frame(frame_tareas)
        frame_tarea_left.grid(row=0, column=0, padx=20, sticky="n")

        Label(frame_tarea_left, text="Tarea - Responsable").pack(anchor="w")

        self.tarea_responsable = Entry(frame_tarea_left, width=40)
        self.tarea_responsable.pack(anchor="w", pady=5)

        self.btn_agregar_tarea = Button(
            frame_tarea_left, text="Agregar tarea"
        )
        self.btn_agregar_tarea.pack(anchor="w", pady=5)

        # DERECHA
        frame_tarea_right = Frame(frame_tareas)
        frame_tarea_right.grid(row=0, column=1, padx=20, sticky="n")

        Label(frame_tarea_right, text="Tarea - Descripción").pack(anchor="w")

        self.tarea_desc = Text(frame_tarea_right, width=50, height=4)
        self.tarea_desc.pack(anchor="w")

        Label(frame_tarea_right, text="Tareas agregadas").pack(anchor="w", pady=5)

        self.lista_tareas = Listbox(
            frame_tarea_right, width=50, height=5
        )
        self.lista_tareas.pack(anchor="w")

        # =======================
        # FRAME ASISTENTES
        # =======================
        frame_asistentes = Frame(self.main_frame, padx=10, pady=10)
        frame_asistentes.grid(row=5, column=0, sticky="w")

        # IZQUIERDA
        frame_asis_left = Frame(frame_asistentes)
        frame_asis_left.grid(row=0, column=0, padx=20, sticky="n")

        Label(frame_asis_left, text="Asistente - Nombre").pack(anchor="w")
        self.asistente_nombre = Entry(frame_asis_left, width=35)
        self.asistente_nombre.pack(anchor="w", pady=3)

        Label(frame_asis_left, text="Rol").pack(anchor="w")
        self.asistente_rol = ttk.Combobox(
            frame_asis_left,
            values=[
                "Ninguno",
                "Presidente",
                "Vicepresidente",
                "Secretario",
                "Publicista",
                "Web Master",
                "Community Manager"
            ],
            state="readonly",
            width=35
        )
        self.asistente_rol.pack(anchor="w", pady=3)
        self.asistente_rol.set("Ninguno")

        Label(frame_asis_left, text="Tipo").pack(anchor="w")
        self.asistente_tipo = ttk.Combobox(
            frame_asis_left,
            values=["Staff", "Voluntario"],
            state="readonly",
            width=33
        )
        self.asistente_tipo.pack(anchor="w", pady=3)
        self.asistente_tipo.set("Staff")

        Label(frame_asis_left, text="Estado").pack(anchor="w")
        self.asistente_estado = ttk.Combobox(
            frame_asis_left,
            values=["Presente", "No asistió"],
            state="readonly",
            width=33
        )
        self.asistente_estado.pack(anchor="w", pady=3)
        self.asistente_estado.set("Presente")

        self.btn_agregar_asistente = Button(
            frame_asis_left, text="Agregar asistente"
        )
        self.btn_agregar_asistente.pack(anchor="w", pady=5)

        # DERECHA
        frame_asis_right = Frame(frame_asistentes)
        frame_asis_right.grid(row=0, column=1, padx=20, sticky="n")

        Label(frame_asis_right, text="Asistentes agregados").pack(anchor="w")

        self.lista_asistentes = Listbox(
            frame_asis_right, width=55, height=8
        )
        self.lista_asistentes.pack(anchor="w")


        # =======================
        # BOTONES FINALES
        # =======================
        frame_botones = Frame(self.main_frame, padx=10, pady=20)
        frame_botones.grid(row=6, column=0, sticky="w")

        self.btn_logo = Button(frame_botones, text="Seleccionar logo")
        self.btn_logo.grid(row=0, column=0, padx=5)

        self.btn_exportar = Button(frame_botones, text="Exportar acta")
        self.btn_exportar.grid(row=0, column=1, padx=5)

    # ----- GETTERS -----
    def get_fecha(self):
        return self.fecha_entry.get()

    def get_hora_inicio(self):
        return self.hora_inicio_entry.get()

    def get_hora_fin(self):
        return self.hora_fin_entry.get()

    def get_lugar(self):
        return self.lugar_entry.get()

    def get_modalidad(self):
        return self.modalidad.get()
    
    def get_orden_input(self):
        return self.orden_entry.get()
    
    def get_discusion_titulo(self):
        return self.discusion_titulo.get()

    def get_discusion_desc(self):
        return self.discusion_desc.get("1.0", END)

    # ----- CONTROL UI -----
    def limpiar_orden_input(self):
        self.orden_entry.delete(0, END)

    def agregar_orden_a_lista(self, texto):
        self.lista_orden.insert(END, texto)
    
    def limpiar_discusion(self):
        self.discusion_titulo.delete(0, END)
        self.discusion_desc.delete("1.0", END)

    def agregar_discusion_lista(self, texto):
        self.lista_discusion.insert(END, texto)

    def iniciar(self):
        self.root.mainloop()
