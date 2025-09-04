import tkinter as tk    
from tkinter import ttk, messagebox
from tkinter.font import BOLD
import util.generic as utl
from forms.form_master import MasterPanel
import random, smtplib


class App:

    def generar_captcha(self):
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        operacion = random.choice(["+", "-", "*"])

        if operacion == "+":
            self.respuesta_correcta = a + b
        elif operacion == "-":
            self.respuesta_correcta = a - b
        elif operacion == "*":
            self.respuesta_correcta = a * b

        return f"¿Cuánto es {a} {operacion} {b}?"

    def enviar_token(self, sender, password, receiver, token):
        subject = "Token de verificacion"
        body = f"Tu token de acceso es: {token}"
        message = f"From: {sender}\nTo: {receiver}\nSubject: {subject}\n\n{body}"

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        try:
            server.login(sender, password)  
            server.sendmail(sender, receiver, message)
            server.quit()
            return True
        except smtplib.SMTPAuthenticationError:
            messagebox.showerror(message="No se pudo iniciar sesion en el servidor SMTP", title="Error")
            return False

    def verificar(self):
        corr = self.correo.get()
        password = self.password.get()
        captcha = self.captcha.get()

        # Validación de correo con '@'
        if "@" not in corr:
            messagebox.showerror(message="El correo ingresado no es válido", title="Error")
            return

        # Validación del captcha
        if not captcha.isdigit() or int(captcha) != self.respuesta_correcta:
            messagebox.showerror(message="El CAPTCHA no es correcto", title="Error")
            return

        # Guardar correo
        self.usuario_correo = corr  

        # Validación de contraseña
        if password == "123":
            # 1. Generar token
            self.token = "".join([str(random.randint(0,9)) for _ in range(7)])

            
            sender = "jjoselopezp@unimonserrate.edu.co"
            receiver = self.usuario_correo
            sender_password = "drcb tuzy dicx wyve"

            if self.enviar_token(sender, sender_password, receiver, self.token):
                # 2. Abrir ventana de verificación
                self.abrir_verificacion_token()
        else:
            messagebox.showerror(message="La contraseña no es correcta", title="Mensaje") 

    def abrir_verificacion_token(self):
        ventana_token = tk.Toplevel(self.ventana)
        ventana_token.title("Verificación de Token")
        ventana_token.geometry("400x200")
        utl.centrar_ventana(ventana_token, 400, 200)

        tk.Label(ventana_token, text="Ingresa el token que recibiste por correo:", font=('Times',14)).pack(pady=10)
        self.token_entry = ttk.Entry(ventana_token, font=('Times',14))
        self.token_entry.pack(pady=10)

        def comprobar_token():
            if self.token_entry.get() == self.token:
                messagebox.showinfo(message="Verificación exitosa", title="Correcto")
                self.ventana.destroy()
                MasterPanel()
            else:
                messagebox.showerror(message="El token ingresado no es correcto", title="Error")

        tk.Button(ventana_token, text="Verificar", font=('Times',14, BOLD), bg='#3a7ff6', fg='white', command=comprobar_token).pack(pady=20)

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title('Inicio de sesion')
        self.ventana.geometry('800x700')
        self.ventana.config(bg='#fcfcfc')
        self.ventana.resizable(width=0, height=0)
        utl.centrar_ventana(self.ventana,800,700)

        logo = utl.leer_imagen("./imagenes/logo.png",(200,200))

        # frame_logo
        frame_logo = tk.Frame(self.ventana, bd=0, width=300, relief=tk.SOLID, padx=10, pady=10, bg='#3a7ff6')
        frame_logo.pack(side="left", expand=tk.NO, fill=tk.BOTH)
        label = tk.Label(frame_logo, image=logo, bg='#3a7ff6')
        label.place(x=0,y=0,relwidth=1, relheight=1)

        # frame_form
        frame_form = tk.Frame(self.ventana, bd=0, relief=tk.SOLID, bg='#fcfcfc')
        frame_form.pack(side="right", expand=tk.YES, fill=tk.BOTH)

        # frame_form_top
        frame_form_top = tk.Frame(frame_form, height=50, bd=0, relief=tk.SOLID, bg='black')
        frame_form_top.pack(side="top", fill=tk.X)
        title = tk.Label(frame_form_top, text="Inicio de Sesion", font=('Times',30), fg="#666a88",bg='#fcfcfc',pady=50)
        title.pack(expand=tk.YES, fill=tk.BOTH)

        # frame_form_fill
        frame_form_fill = tk.Frame(frame_form, height=50, bd=0, relief=tk.SOLID, bg='#fcfcfc')
        frame_form_fill.pack(side="bottom", expand=tk.YES, fill=tk.BOTH)

        # Correo
        etiqueta_correo = tk.Label(frame_form_fill, text="Correo Electronico", font=('Times', 14), fg="#666a88", bg='#fcfcfc', anchor='w')
        etiqueta_correo.pack(fill=tk.X, padx=20,pady=5)
        self.correo = ttk.Entry(frame_form_fill, font=('Times',14))
        self.correo.pack(fill=tk.X, padx=20, pady=20)

        # Contraseña
        etiqueta_password = tk.Label(frame_form_fill, text="Contraseña", font=('Times', 14), fg="#666a88", bg='#fcfcfc', anchor='w')
        etiqueta_password.pack(fill=tk.X, padx=20,pady=5)
        self.password = ttk.Entry(frame_form_fill, font=('Times',14))
        self.password.pack(fill=tk.X, padx=20, pady=20)
        self.password.config(show="*")

        # CAPTCHA debajo de contraseña
        self.pregunta = self.generar_captcha()
        etiqueta_captcha = tk.Label(frame_form_fill, text=self.pregunta, font=('Times', 14), fg="#666a88", bg='#fcfcfc', anchor='w')
        etiqueta_captcha.pack(fill=tk.X, padx=20,pady=5)
        self.captcha = ttk.Entry(frame_form_fill, font=('Times',14))
        self.captcha.pack(fill=tk.X, padx=20, pady=20)

        # Botón inicio
        inicio = tk.Button(frame_form_fill,text="Inciar Sesion", font=('Times',15, BOLD),bg='#3a7ff6', bd=0,fg='#ffffff', command=self.verificar)
        inicio.pack(fill=tk.X, padx=20, pady=20)
        inicio.bind("<Return>", (lambda event: self.verificar()))

        self.ventana.mainloop()
