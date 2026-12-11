import re
import hashlib
from tkinter import messagebox
import customtkinter as ctk
from database import conexion

BG = "#0f0b1a"
CARD = "#1a1428"
INPUT = "#241b3a"
PURPLE = "#7c3aed"
PURPLE_HOVER = "#6d28d9"
PURPLE_SOFT = "#a78bfa"
TEXT = "#ede9fe"
MUTED = "#8b7fb0"
FONT = "Segoe UI"
ctk.set_appearance_mode("dark")
cursor = conexion.cursor()

def validar_correo(correo):
    patron = r'^[\w.+-]+@[\w-]+\.[\w.-]+$'
    return re.match(patron, correo) is not None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def limpiar_registro():
    for campo in (entrada_nombre, entrada_usuario, entrada_correo,
                  entrada_telefono, entrada_password, entrada_confirmar):
        campo.delete(0, "end")

def limpiar_login():
    entrada_correo_login.delete(0, "end")
    entrada_password_login.delete(0, "end")

def registrar():
    nombre = entrada_nombre.get().strip()
    usuario = entrada_usuario.get().strip()
    correo = entrada_correo.get().strip()
    telefono = entrada_telefono.get().strip()
    password = entrada_password.get()
    confirmar = entrada_confirmar.get()
    if not all([nombre, usuario, correo, telefono, password, confirmar]):
        messagebox.showwarning("Error", "Completa todos los campos")
        return
    if not validar_correo(correo):
        messagebox.showerror("Error", "Correo inválido")
        return
    if password != confirmar:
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
        mostrar_login()
    except Exception as e:
        if "UNIQUE" in str(e):
            messagebox.showerror("Error", "El correo o usuario ya está registrado")
        else:
            messagebox.showerror("Error", f"Error: {e}")

def iniciar_sesion():
    correo = entrada_correo_login.get().strip()
    password = entrada_password_login.get()
    if not correo or not password:
        messagebox.showwarning("Error", "Completa los campos")
        return
    cursor.execute(
        "SELECT id FROM usuarios WHERE correo = ? AND contrasena = ?",
        (correo, hash_password(password))
    )
    if cursor.fetchone():
        ventana_bienvenida(correo)
    else:
        messagebox.showerror("Error", "Correo o contraseña incorrectos")
        
def ventana_bienvenida(correo):
    bienvenida = ctk.CTkToplevel(ventana)
    bienvenida.title("Bienvenido")
    bienvenida.geometry("380x300")
    bienvenida.resizable(False, False)
    bienvenida.configure(fg_color=BG)
    bienvenida.after(100, bienvenida.focus)
    tarjeta = ctk.CTkFrame(bienvenida, fg_color=CARD, corner_radius=20)
    tarjeta.pack(fill="both", expand=True, padx=20, pady=20)
    ctk.CTkLabel(tarjeta, text="¡Hola!", font=(FONT, 26, "bold"),
                 text_color=TEXT).pack(pady=(28, 0))
    ctk.CTkLabel(tarjeta, text=correo, font=(FONT, 13),
                 text_color=PURPLE_SOFT).pack(pady=(2, 14))
    saldo = ctk.CTkFrame(tarjeta, fg_color=INPUT, corner_radius=14)
    saldo.pack(padx=30, fill="x")
    ctk.CTkLabel(saldo, text="Saldo", font=(FONT, 11),
                 text_color=MUTED).pack(pady=(10, 0))
    ctk.CTkLabel(saldo, text="$ 0.00", font=(FONT, 24, "bold"),
                 text_color=TEXT).pack(pady=(0, 10))
    def cerrar():
        bienvenida.destroy()
        limpiar_login()
    ctk.CTkButton(tarjeta, text="Cerrar sesión", height=38, corner_radius=10,
                  fg_color="transparent", border_width=2, border_color=PURPLE,
                  hover_color=INPUT, text_color=PURPLE_SOFT,
                  font=(FONT, 13, "bold"), command=cerrar).pack(pady=22)

def mostrar_login():
    registro.pack_forget()
    limpiar_registro()
    limpiar_login()
    login.pack(fill="both", expand=True, padx=25, pady=25)

def mostrar_registro():
    login.pack_forget()
    limpiar_login()
    registro.pack(fill="both", expand=True, padx=25, pady=25)

def crear_entrada(padre, placeholder, oculto=False):
    entrada = ctk.CTkEntry(
        padre, placeholder_text=placeholder, height=42, corner_radius=10,
        fg_color=INPUT, border_color=INPUT, border_width=2,
        text_color=TEXT, placeholder_text_color=MUTED,
        font=(FONT, 13), show="•" if oculto else ""
    )
    entrada.pack(padx=30, pady=6, fill="x")
    # Borde morado al enfocar el campo
    entrada.bind("<FocusIn>", lambda e: entrada.configure(border_color=PURPLE), add="+")
    entrada.bind("<FocusOut>", lambda e: entrada.configure(border_color=INPUT), add="+")
    return entrada

def boton_principal(padre, texto, comando):
    return ctk.CTkButton(
        padre, text=texto, command=comando, height=44, corner_radius=10,
        fg_color=PURPLE, hover_color=PURPLE_HOVER, text_color="white",
        font=(FONT, 14, "bold")
    )

def boton_enlace(padre, texto, comando):
    return ctk.CTkButton(
        padre, text=texto, command=comando, height=30,
        fg_color="transparent", hover_color=CARD, text_color=PURPLE_SOFT,
        font=(FONT, 12)
    )

ventana = ctk.CTk()
ventana.title("PupiCoDi")
ventana.geometry("420x690")
ventana.resizable(False, False)
ventana.configure(fg_color=BG)
registro = ctk.CTkFrame(ventana, fg_color=CARD, corner_radius=24)
ctk.CTkLabel(registro, text="PupiCoDi", font=(FONT, 14, "bold"),
             text_color=PURPLE_SOFT).pack(pady=(24, 0))
ctk.CTkLabel(registro, text="Crear cuenta", font=(FONT, 26, "bold"),
             text_color=TEXT).pack()
ctk.CTkLabel(registro, text="Regístrate para empezar", font=(FONT, 12),
             text_color=MUTED).pack(pady=(0, 14))
entrada_correo = crear_entrada(registro, "Correo electrónico")
entrada_telefono = crear_entrada(registro, "Teléfono")
entrada_nombre = crear_entrada(registro, "Nombre completo")
entrada_usuario = crear_entrada(registro, "Usuario")
entrada_password = crear_entrada(registro, "Contraseña", oculto=True)
entrada_confirmar = crear_entrada(registro, "Confirmar contraseña", oculto=True)
boton_principal(registro, "Registrarse", registrar).pack(padx=30, pady=(18, 6), fill="x")
boton_enlace(registro, "¿Ya tienes cuenta? Inicia sesión", mostrar_login).pack(pady=(0, 14))
login = ctk.CTkFrame(ventana, fg_color=CARD, corner_radius=24)
ctk.CTkLabel(login, text="PupiCoDi", font=(FONT, 14, "bold"),
             text_color=PURPLE_SOFT).pack(pady=(70, 0))
ctk.CTkLabel(login, text="Iniciar sesión", font=(FONT, 26, "bold"),
             text_color=TEXT).pack()
ctk.CTkLabel(login, text="Qué bueno verte de nuevo", font=(FONT, 12),
             text_color=MUTED).pack(pady=(0, 24))
entrada_correo_login = crear_entrada(login, "Correo electrónico")
entrada_password_login = crear_entrada(login, "Contraseña", oculto=True)
boton_principal(login, "Iniciar sesión", iniciar_sesion).pack(padx=30, pady=(22, 6), fill="x")
boton_enlace(login, "¿No tienes cuenta? Regístrate", mostrar_registro).pack()
entrada_password_login.bind("<Return>", lambda e: iniciar_sesion())
entrada_confirmar.bind("<Return>", lambda e: registrar())
mostrar_registro()
ventana.mainloop()
conexion.close()