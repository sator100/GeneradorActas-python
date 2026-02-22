# controller/controller.py

from tkinter import filedialog, messagebox
from model.acta import ActaReunion
from view.vista_aca import VistaActa
from service.generateReport import GeneradorWord

class ControladorActa:

    def __init__(self):
        self.vista = VistaActa()
        self.generador = GeneradorWord()

        self.logo_path = None
        self.ordenDia = []
        self.discusion = []
        self.pendiente = []
        self.tarea = []
        self.asistente = []

        # Conectar eventos
        self.vista.btn_logo.config(command=self.seleccionar_logo)
        self.vista.btn_exportar.config(command=self.exportar_acta)
        self.vista.btn_agregar_orden.config(command=self.agregar_orden_dia)
        self.vista.btn_agregar_discusion.config(command=self.agregar_discusion)
        self.vista.btn_agregar_pendiente.config(command=self.agregar_pendiente)
        self.vista.btn_agregar_tarea.config(command=self.agregar_tarea)
        self.vista.btn_agregar_asistente.config(command=self.agregar_asistente)

    def iniciar(self):
        self.vista.iniciar()

    # ----- LÓGICA -----
    def seleccionar_logo(self):
        self.logo_path = filedialog.askopenfilename(
            title="Seleccionar logo",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg")]
        )

        if self.logo_path:
            messagebox.showinfo("Logo", "Logo seleccionado correctamente")

    def exportar_acta(self):
        if not self.logo_path:
            messagebox.showerror("Error", "Debe seleccionar un logo")
            return

        ruta = filedialog.asksaveasfilename(
            defaultextension=".docx",
            filetypes=[("Documento Word", "*.docx")],
            title="Guardar ACTA DE REUNIÓN"
        )

        if not ruta:
            return

        acta = ActaReunion(
            self.vista.get_fecha(),
            self.vista.get_hora_inicio(),
            self.vista.get_hora_fin(),
            self.vista.get_lugar(),
            self.vista.get_modalidad(),
            self.logo_path,
            self.ordenDia,
            self.discusion,
            self.pendiente,
            self.tarea,
            self.asistente
        )

        self.generador.generar(acta, ruta)
        messagebox.showinfo("Éxito", "Acta exportada correctamente")
    
    def agregar_orden_dia(self):
        texto = self.vista.get_orden_input().strip()

        if not texto:
            messagebox.showerror("Error", "El punto del orden del día está vacío")
            return

        self.ordenDia.append(texto)
        self.vista.agregar_orden_a_lista(texto)
        self.vista.limpiar_orden_input()
    
    def agregar_discusion(self):
        titulo = self.vista.get_discusion_titulo().strip()
        descripcion = self.vista.get_discusion_desc().strip()

        if not titulo or not descripcion:
            messagebox.showerror("Error", "Debe completar título y descripción")
            return

        self.discusion.append({
            "titulo": titulo,
            "descripcion": descripcion
        })

        self.vista.agregar_discusion_lista(titulo)
        self.vista.limpiar_discusion()
    
    def agregar_pendiente(self):
        texto = self.vista.pendiente_entry.get().strip()

        if not texto:
            messagebox.showerror("Error", "El pendiente no puede estar vacío")
            return

        self.pendiente.append(texto)
        self.vista.lista_pendientes.insert("end", texto)
        self.vista.pendiente_entry.delete(0, "end")
    
    def agregar_tarea(self):
        responsable = self.vista.tarea_responsable.get().strip()
        descripcion = self.vista.tarea_desc.get("1.0", "end").strip()

        if not responsable or not descripcion:
            messagebox.showerror(
                "Error", "Debe ingresar responsable y descripción"
            )
            return

        self.tarea.append({
            "responsable": responsable,
            "descripcion": descripcion
        })

        self.vista.lista_tareas.insert("end", responsable)
        self.vista.tarea_responsable.delete(0, "end")
        self.vista.tarea_desc.delete("1.0", "end")
    
    def agregar_asistente(self):
        nombre = self.vista.asistente_nombre.get().strip()
        rol = self.vista.asistente_rol.get().strip()
        tipo = self.vista.asistente_tipo.get().strip()
        estado = self.vista.asistente_estado.get().strip()

        if not all([nombre, rol, tipo, estado]):
            messagebox.showerror(
                "Error", "Complete todos los campos del asistente"
            )
            return

        asistente = {
            "nombre": nombre,
            "rol": rol,
            "tipo": tipo,
            "estado": estado
        }

        self.asistente.append(asistente)
        self.vista.lista_asistentes.insert(
            "end", f"{nombre} - {estado}"
        )

        self.vista.asistente_nombre.delete(0, "end")
        self.vista.asistente_rol.delete(0, "end")
        self.vista.asistente_tipo.delete(0, "end")
        self.vista.asistente_estado.delete(0, "end")