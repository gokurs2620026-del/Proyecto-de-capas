import tkinter as tk
from tkinter import messagebox
from negocio import registrar_usuario, iniciar_sesion, actualizar_usuario

class LoginWindow(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg="#f0f0f0")
        self.app = app
        self.pack(fill="both", expand=True)

        card = tk.Frame(self, bg="white", bd=0, relief="flat")
        card.place(relx=0.5, rely=0.5, anchor="center", width=400, height=400)

        tk.Label(card, text="🔑 INICIO DE SESIÓN", bg="white",
                 font=("Arial", 16, "bold")).pack(pady=(20, 20))

        tk.Label(card, text="Documento", bg="white", anchor="w").pack(fill="x", padx=60)
        self.entry_documento = tk.Entry(card, font=("Arial", 12), bd=1, relief="solid")
        self.entry_documento.pack(ipady=6, padx=60, fill="x")

        tk.Label(card, text="Contraseña", bg="white", anchor="w").pack(fill="x", padx=60, pady=(15, 0))
        self.entry_contraseña = tk.Entry(card, font=("Arial", 12), bd=1, relief="solid", show="*")
        self.entry_contraseña.pack(ipady=6, padx=60, fill="x")

        tk.Button(card, text="Iniciar Sesión", bg="#6a0dad", fg="white",
                  font=("Arial", 12, "bold"), relief="flat", cursor="hand2",
                  command=self.iniciar_sesion).pack(pady=20, ipadx=15, ipady=6)

        tk.Label(card, text="¿No tienes cuenta?", bg="white").pack()
        tk.Button(card, text="Crear una cuenta", fg="blue", bg="white",
                  font=("Arial", 10, "underline"), relief="flat", cursor="hand2",
                  command=self.abrir_registro).pack()

    def iniciar_sesion(self):
        documento = self.entry_documento.get()
        contraseña = self.entry_contraseña.get()

        valido, resultado = iniciar_sesion(documento, contraseña)
        if valido:
            self.destroy()
            PerfilWindow(self.master, self.app, resultado)
        else:
            messagebox.showerror("Error", resultado)

    def abrir_registro(self):
        self.destroy()
        RegistroWindow(self.master, self.app)


class RegistroWindow(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg="#f0f0f0")
        self.app = app
        self.pack(fill="both", expand=True)

        card = tk.Frame(self, bg="white", bd=0, relief="flat")
        card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=500)

        tk.Label(card, text=" Crear Cuenta", bg="white", font=("Arial", 18, "bold")).pack(pady=15)

        self.entry_documento = self.crear_campo(card, "Documento")
        self.entry_nombre = self.crear_campo(card, "Nombre")
        self.entry_apellidos = self.crear_campo(card, "Apellidos")
        self.entry_fecha = self.crear_campo(card, "Fecha nacimiento (YYYY-MM-DD)")
        self.entry_diagnostico = self.crear_campo(card, "Diagnóstico")
        self.entry_contraseña = self.crear_campo(card, "Contraseña", show="*")

        tk.Button(card, text="SIGN UP", bg="#4da6ff", fg="white",
                  font=("Arial", 13, "bold"), relief="flat", cursor="hand2",
                  command=self.registrar).pack(pady=20, ipadx=40, ipady=8)

        tk.Button(card, text="Volver", fg="red", bg="white", relief="flat",
                  cursor="hand2", command=self.volver).pack()

    def crear_campo(self, parent, texto, show=""):
        tk.Label(parent, text=texto, bg="white", anchor="w").pack(fill="x", padx=50)
        entry = tk.Entry(parent, font=("Arial", 12), bd=1, relief="solid", show=show)
        entry.pack(ipady=6, padx=50, fill="x", pady=(0, 10))
        return entry

    def registrar(self):
        documento = self.entry_documento.get()
        nombre = self.entry_nombre.get()
        apellidos = self.entry_apellidos.get()
        fecha = self.entry_fecha.get()
        diagnostico = self.entry_diagnostico.get()
        contraseña = self.entry_contraseña.get()

        valido, mensaje = registrar_usuario(documento, nombre, apellidos, fecha, diagnostico, contraseña)
        if valido:
            messagebox.showinfo("Registro exitoso", mensaje)
            self.destroy()
            LoginWindow(self.master, self.app)
        else:
            messagebox.showwarning("Error", mensaje)

    def volver(self):
        self.destroy()
        LoginWindow(self.master, self.app)


class PerfilWindow(tk.Frame):
    def __init__(self, master, app, usuario):
        super().__init__(master, bg="white")
        self.app = app
        self.usuario = usuario
        self.pack(fill="both", expand=True)

        tk.Label(self, text="👤 Perfil del Usuario", bg="white", font=("Arial", 18, "bold")).pack(pady=15)

        self.campos_labels = {}
        for campo, valor in usuario.items():
            if campo not in ("contraseña", "documento"):
                lbl = tk.Label(self, text=f"{campo.capitalize()}: {valor}", bg="white", font=("Arial", 12))
                lbl.pack(pady=5)
                self.campos_labels[campo] = lbl

        tk.Button(self, text="Editar perfil", bg="#6a0dad", fg="white", relief="flat",
                  command=self.editar_perfil).pack(pady=10, ipadx=10, ipady=5)

        tk.Button(self, text="Cerrar sesión", bg="red", fg="white", relief="flat",
                  command=self.cerrar_sesion).pack(pady=10, ipadx=10, ipady=5)

    def editar_perfil(self):
        EditarPerfilWindow(self.master, self.app, self.usuario, self)

    def actualizar_perfil(self, usuario_actualizado):
        self.usuario = usuario_actualizado
        for campo, valor in usuario_actualizado.items():
            if campo in self.campos_labels:
                self.campos_labels[campo].config(text=f"{campo.capitalize()}: {valor}")

    def cerrar_sesion(self):
        self.destroy()
        LoginWindow(self.master, self.app)


class EditarPerfilWindow(tk.Toplevel):
    def __init__(self, master, app, usuario, perfil_window):
        super().__init__(master)
        self.app = app
        self.usuario = usuario
        self.perfil_window = perfil_window
        self.title("Editar Perfil")
        self.geometry("400x400")
        self.config(bg="white")

        tk.Label(self, text="Editar Perfil", bg="white", font=("Arial", 16, "bold")).pack(pady=10)

        self.entries = {}
        for campo, valor in usuario.items():
            if campo not in ("contraseña", "documento"):
                tk.Label(self, text=f"{campo.capitalize()}:", bg="white").pack()
                entry = tk.Entry(self)
                entry.insert(0, valor)
                entry.pack(pady=5)
                self.entries[campo] = entry

        tk.Button(self, text="Guardar cambios", bg="#6a0dad", fg="white", relief="flat",
                  command=self.guardar_cambios).pack(pady=15, ipadx=10, ipady=5)

    def guardar_cambios(self):
        for campo, entry in self.entries.items():
            self.usuario[campo] = entry.get()

        actualizado = actualizar_usuario(self.usuario)
        if actualizado:
            messagebox.showinfo("Éxito", "Perfil actualizado correctamente")
            self.perfil_window.actualizar_perfil(self.usuario)
            self.destroy()
