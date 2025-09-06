import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class Usuario:
    def __init__(self, nombre, apellidos, email, nickname, clave):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.nickname = nickname
        self.clave = clave

usuarios = []


def guardarUsuario(nombre, apellidos, email, nickname, clave):
    nuevo = Usuario(nombre, apellidos, email, nickname, clave)
    usuarios.append(nuevo)
    messagebox.showinfo("Registro exitoso", f"Usuario {nickname} registrado correctamente")


def validarUsuario(nickname, clave):
    for u in usuarios:
        if u.nickname == nickname and u.clave == clave:
            return u
    return None


class FrmRegUser(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Registrar Usuario")
        self.geometry("400x300")

        tk.Label(self, text="Nombre").pack()
        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.pack()

        tk.Label(self, text="Apellidos").pack()
        self.entry_apellidos = tk.Entry(self)
        self.entry_apellidos.pack()

        tk.Label(self, text="Email").pack()
        self.entry_email = tk.Entry(self)
        self.entry_email.pack()

        tk.Label(self, text="Nickname").pack()
        self.entry_nickname = tk.Entry(self)
        self.entry_nickname.pack()

        tk.Label(self, text="Clave").pack()
        self.entry_clave = tk.Entry(self, show="*")
        self.entry_clave.pack()

        tk.Button(self, text="Guardar", command=self.guardar).pack(pady=10)

    def guardar(self):
        nombre = self.entry_nombre.get()
        apellidos = self.entry_apellidos.get()
        email = self.entry_email.get()
        nickname = self.entry_nickname.get()
        clave = self.entry_clave.get()

        if not (nombre and apellidos and email and nickname and clave):
            messagebox.showwarning("Campos vacíos", "Debe llenar todos los campos")
            return

        guardarUsuario(nombre, apellidos, email, nickname, clave)
        self.destroy()


class FrmDashboard(tk.Toplevel):
    def __init__(self, parent, usuario):
        super().__init__(parent)
        self.title("Dashboard")
        self.geometry("400x300")

        tk.Label(self, text=f"Bienvenido {usuario.nombre} {usuario.apellidos}", font=("Arial", 14)).pack(pady=20)

        
        try:
            img = Image.open("default.png") 
        except:
            img = Image.new("RGB", (100, 100), color="gray")  

        img = img.resize((100, 100))
        self.photo = ImageTk.PhotoImage(img)
        tk.Label(self, image=self.photo).pack()


class FrmLogin(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login")
        self.geometry("400x200")

        tk.Label(self, text="Nickname").pack()
        self.entry_nickname = tk.Entry(self)
        self.entry_nickname.pack()

        tk.Label(self, text="Clave").pack()
        self.entry_clave = tk.Entry(self, show="*")
        self.entry_clave.pack()

        tk.Button(self, text="Ingresar", command=self.login).pack(pady=5)
        tk.Button(self, text="Registrar Usuario", command=self.abrirRegistro).pack(pady=5)

    def login(self):
        nickname = self.entry_nickname.get()
        clave = self.entry_clave.get()

        user = validarUsuario(nickname, clave)
        if user:
            messagebox.showinfo("Login exitoso", f"Bienvenido {user.nombre}")
            FrmDashboard(self, user)
        else:
            messagebox.showerror("Error", "Usuario o clave incorrectos")

    def abrirRegistro(self):
        FrmRegUser(self)


if __name__ == "__main__":
    app = FrmLogin()
    app.mainloop()
