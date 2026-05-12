import customtkinter as ctk
from logica import buscar_estudiantes, ASIGANTIRAS, validar_notas, validar_asistencia, calcular_estado, ESTUDIANTES

def buscar():
    doc = entry_doc.get().strip()
    nombre = buscar_estudiantes(doc)
    if not nombre:
        #lbl_resultado.configure(text="Estudiante no encontrado", text_color="red")
        #_habilitar_formulario(False)
        return
    entry_nombre.configure(state="normal")
    entry_nombre.delete(0, "end")
    entry_nombre.insert(0, nombre)
    entry_nombre.configure(state="disabled")
    #lbl_resultado.configure(text="Estudiante encontrado. Complete los datos.", text_color="green")
    #_habilitar_formulario(True)







app = ctk.CTk()
app.title("Sistema academico - Custometkinter")
app.geometry("400x620")

ctk.CTkLabel(app, text="Documento:").pack(pady=5)
entry_doc = ctk.CTkEntry(app)
entry_doc.pack()

ctk.CTkButton(app, text="Buscar estudiante", command=buscar).pack(pady=8)

ctk.CTkLabel(app, text="Nombre Estudiantes:").pack(pady=5)
entry_nombre = ctk.CTkEntry(app, state="disabled")
entry_nombre.pack()

app.mainloop()
