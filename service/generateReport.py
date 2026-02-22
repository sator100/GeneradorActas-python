# service/generateReport.py

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


class GeneradorWord:

    def generar(self, acta, ruta):
        doc = Document()

        # TÍTULO
        p = doc.add_paragraph("ACTA DE REUNIÓN")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)
            run.bold = True

        # LOGO
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.add_run().add_picture(acta.logo_path, width=Inches(2))

        # DATOS GENERALES
        datos = [
            f"Fecha: {acta.fecha}",
            f"Hora de inicio: {acta.hora_inicio}",
            f"Hora de finalización: {acta.hora_fin}",
            f"Lugar: {acta.lugar}",
            f"Modalidad: {acta.modalidad}"
        ]

        for dato in datos:
            p = doc.add_paragraph(dato)
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)
        
        p = doc.add_paragraph("\nORDEN DEL DÍA")
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)
            run.bold = True

        for item in acta.ordenDia:
            p = doc.add_paragraph(f"- {item}")
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)
        
        p = doc.add_paragraph("\nDISCUSIÓN")
        p.runs[0].bold = True
        p.runs[0].font.size = Pt(14)

        for d in acta.discusion:
            t = doc.add_paragraph(d["titulo"])
            t.runs[0].bold = True
            t.runs[0].font.size = Pt(11)

            desc = doc.add_paragraph(d["descripcion"])
            desc.runs[0].font.size = Pt(11)
        
        # ---- PENDIENTES ----
        p = doc.add_paragraph("\nPENDIENTES")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)
            run.bold = True

        for pend in acta.pendiente:
            pr = doc.add_paragraph(pend)
            pr.alignment = WD_ALIGN_PARAGRAPH.CENTER

            for run in pr.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)

        # ---- TAREAS ----
        p = doc.add_paragraph("\nTAREAS")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)
            run.bold = True

        for tarea in acta.tarea:
            t = doc.add_paragraph(tarea["responsable"])
            t.alignment = WD_ALIGN_PARAGRAPH.CENTER

            for run in t.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)
                run.bold = True

            d = doc.add_paragraph(tarea["descripcion"])
            d.alignment = WD_ALIGN_PARAGRAPH.CENTER

            for run in d.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)

        #---- VARIOS -------
        p = doc.add_paragraph("\nVARIOS")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)
            run.bold = True

        v = doc.add_paragraph("Varios")
        v.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for run in v.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(11)
        
        #----- ASISTENTES ----------

        def agregar_asistente_coloreado(doc, rol, estado):
            p = doc.add_paragraph(style="List Bullet")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT

            # Texto normal
            run1 = p.add_run(f"{rol}: ")
            run1.font.name = "Times New Roman"
            run1.font.size = Pt(11)

            # Estado coloreado
            run2 = p.add_run(estado)
            run2.font.name = "Times New Roman"
            run2.font.size = Pt(11)
            run2.bold = True

            if estado.lower() == "presente":
                run2.font.color.rgb = RGBColor(0, 128, 0)  # Verde
            else:
                run2.font.color.rgb = RGBColor(200, 0, 0)  # Rojo
        
        p = doc.add_paragraph("ASISTENTES")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.name = "Times New Roman"
        p.runs[0].font.size = Pt(14)
        p.runs[0].bold = True

        # STAFF
        doc.add_paragraph("\nStaff").runs[0].bold = True

        roles_staff = [
            "Presidente",
            "Vicepresidente",
            "Secretario",
            "Publicista",
            "Web Master",
            "Community Manager"
        ]

        for rol in roles_staff:
            estado = "No asiste"
            for a in acta.asistente:
                if a["tipo"].lower() == "staff" and a["rol"] == rol:
                    estado = a["estado"]
                    break

            agregar_asistente_coloreado(doc, rol, estado)

        # VOLUNTARIOS
        doc.add_paragraph("\nVoluntarios").runs[0].bold = True

        for a in acta.asistente:
            if a["tipo"].lower() == "voluntario":
                agregar_asistente_coloreado(
                    doc,
                    a["nombre"],
                    a["estado"]
                )

        doc.save(ruta)
