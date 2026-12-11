import tkinter as tk
import hashlib
import re
from tkinter import messagebox
from database import conexion

cursor = conexion.cursor()

def validar_correo(correo):
    patron = r'^[\w.+-]+@[\w-]+\.[\w.-]+$'
    return re.match(patron, correo) is not None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def registrar():
    nombre=entrada_nombre.get().strip()
    usuario=entrada_usuario.get().strip()
    correo=entrada_correo.get().strip()
    password=entrada_password.get()
    confirmar=entrada_confirmar.get()
    telefono=entrada_telefono.get()
    if not nombre or not usuario or not correo or not password or not confirmar or not telefono:
        messagebox.showwarning("Error", "Completa todos los campos")
        return
    if not validar_correo(correo):
        messagebox.showerror("Error", "Correo inválido")
        return
    if password!=confirmar:
        messagebox.showerror("Error", "Las contraseñas no coinciden")
        return
    try:
        cursor.execute(
            """
            INSERT INTO usuarios (nombre, usuario, correo, telefono, contrasena)
            VALUES (?, ?, ?, ?, ?)
            """,
            (nombre, usuario, correo, telefono, hash_password(password))
        )
        conexion.commit()
        messagebox.showinfo("Registro", "¡Cuenta creada correctamente!")
        limpiar_campos()
        mostrar_login()
    except Exception as e:
        if "UNIQUE" in str(e):
            messagebox.showerror("Error", "El correo ya está registrado")
        else:
            messagebox.showerror("Error", f"Error: {e}")

def iniciar_sesion():
    correo = entrada_correo.get().strip()
    password = entrada_password.get()
    if not correo or not password:
        messagebox.showwarning("Error", "Completa los campos")
        return
    cursor.execute(
        """
        SELECT id FROM usuarios
        WHERE correo = ? AND contrasena = ?
        """,
        (correo, hash_password(password))
    )
    resultado = cursor.fetchone()
    if resultado:
        ventana_bienvenida(correo)
    else:
        messagebox.showerror("Error", "Correo o contraseña incorrectos")

def limpiar_campos():
    entrada_correo.delete(0, tk.END)
    entrada_password.delete(0, tk.END)
    entrada_confirmar.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_usuario.delete(0, tk.END)

def ventana_bienvenida(correo):
    bienvenida = tk.Toplevel(ventana)
    bienvenida.title("Bienvenido")
    bienvenida.geometry("350x200")
    tk.Label(bienvenida, text=f"¡Hola, {correo}!", font=("Arial", 20)).pack(pady=30)
    tk.Label(bienvenida, text="Has iniciado sesión correctamente.").pack()
    tk.Label(bienvenida, text="Saldo: 0.00").pack(pady=10)
    tk.Button(bienvenida, text="Cerrar sesión", command=bienvenida.destroy).pack(pady=20)

def mostrar_login():
    registro.pack_forget()
    login.pack(fill="both", expand=True)
    limpiar_campos()

def mostrar_registro():
    login.pack_forget()
    registro.pack(fill="both", expand=True)
    limpiar_campos()

ventana = tk.Tk()
ventana.title("PupiCoDi")
ventana.geometry("350x380")
ventana.resizable(False, False)
registro = tk.Frame(ventana)
tk.Label(registro, text="CREAR CUENTA", font=("Arial", 18, "bold")).pack(pady=15)
tk.Label(registro, text="Correo").pack()
entrada_correo = tk.Entry(registro)
entrada_correo.pack()
tk.Label(registro, text="Teléfono").pack()
entrada_telefono = tk.Entry(registro)
entrada_telefono.pack()
tk.Label(registro, text="Nombre").pack()
entrada_nombre = tk.Entry(registro)
entrada_nombre.pack()
tk.Label(registro, text="Usuario").pack()
entrada_usuario = tk.Entry(registro)
entrada_usuario.pack()
tk.Label(registro, text="Contraseña").pack()
entrada_password = tk.Entry(registro, show="*")
entrada_password.pack()
tk.Label(registro, text="Confirmar contraseña").pack()
entrada_confirmar = tk.Entry(registro, show="*")
entrada_confirmar.pack()
tk.Button(registro, text="Registrarse", command=registrar).pack(pady=10)
tk.Button(registro, text="Ya tengo cuenta - Iniciar sesión", command=mostrar_login).pack()
login = tk.Frame(ventana)
tk.Label(login, text="INICIAR SESIÓN", font=("Arial", 18, "bold")).pack(pady=25)
tk.Label(login, text="Correo").pack()
entrada_correo_login = tk.Entry(login)
entrada_correo_login.pack()
tk.Label(login, text="Contraseña").pack()
entrada_password_login = tk.Entry(login, show="*")
entrada_password_login.pack()

def iniciar_sesion():
    correo = entrada_correo_login.get().strip()
    password = entrada_password_login.get()
    if not correo or not password:
        messagebox.showwarning("Error", "Completa los campos")
        return
    cursor.execute(
        """
        SELECT id FROM usuarios
        WHERE correo = ? AND contrasena = ?
        """,
        (correo, hash_password(password))
    )
    resultado = cursor.fetchone()
    if resultado:
        ventana_bienvenida(correo)
    else:
        messagebox.showerror("Error", "Correo o contraseña incorrectos")
tk.Button(login, text="Iniciar sesión", command=iniciar_sesion).pack(pady=15)
tk.Button(login, text="No tengo cuenta - Registrarme", command=mostrar_registro).pack()
mostrar_registro()
ventana.mainloop()
conexion.close()