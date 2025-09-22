import tkinter as tk
from tkinter import messagebox
from utils import saveJson
import hashlib
import re

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Login")
        self.root.geometry("500x650")
        self.root.configure(bg='#f0f0f0')
        
        # Base de datos simulada (usuario: contraseña_hasheada)
        self.users_file = "users-db.json"
        self.users = saveJson.cargar_diccionario(self.users_file)

        if not self.users:
            self.create_default_admin()
        
        self.create_widgets()
    
    def create_default_admin(self):
        """Crea usuario admin con contraseña hasheada"""
        admin_password = "Admin123!"  # Contraseña administrativa por defecto
        admin_hash = self.hash_password(admin_password)
    
        self.users = {
            'admin': admin_hash
        }
    
        saveJson.guardar_diccionario(self.users, self.users_file)
        print(f"Usuario admin creado con contraseña: {admin_password}")

    def hash_password(self, password):
        """Hashea la contraseña usando SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def validate_password(self, password):
        """
        Valida que la contraseña cumpla con los requisitos de seguridad
        Devuelve: (es_válida, lista_de_errores)
        """
        errors = []
        
        # Requisito 1: Longitud mínima
        if len(password) < 8:
            errors.append("La contraseña debe tener al menos 8 caracteres")
        
        # Requisito 2: Al menos una mayúscula
        if not re.search(r'[A-Z]', password):
            errors.append("La contraseña debe tener al menos una letra mayúscula")
        
        # Requisito 3: Al menos una minúscula  
        if not re.search(r'[a-z]', password):
            errors.append("La contraseña debe tener al menos una letra minúscula")
        
        # Requisito 4: Al menos un número
        if not re.search(r'[0-9]', password):
            errors.append("La contraseña debe tener al menos un número")
        
        # Requisito 5: Al menos un carácter especial
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:"\\|,.<>?]', password):
            errors.append("La contraseña debe tener al menos un carácter especial (!@#$%^&*)")
        
        # Requisito 6: No espacios
        if ' ' in password:
            errors.append("La contraseña no puede contener espacios")
        
        # Si pasa todas las validaciones
        return len(errors) == 0, errors
    
    def check_password_strength(self, event=None):
        """Verifica la fortaleza de la contraseña y actualiza los indicadores visuales"""
        password = self.pass_entry.get()
        
        # Validar la contraseña
        is_valid, errors = self.validate_password(password)
        
        # Actualizar todos los indicadores
        self.update_indicators(password, errors)
        
        # Cambiar color del borde de la contraseña según la fortaleza
        if len(password) == 0:
            self.pass_entry.configure(highlightcolor="#cccccc", highlightbackground="#cccccc")
        elif is_valid:
            self.pass_entry.configure(highlightcolor="#4CAF50", highlightbackground="#4CAF50")
        else:
            self.pass_entry.configure(highlightcolor="#f44336", highlightbackground="#f44336")
    
    def update_indicators(self, password, errors):
        """Actualiza los indicadores visuales de los requisitos de contraseña"""
        # Longitud
        if len(password) >= 8:
            self.length_indicator.config(text="✓ Longitud mínima (8+ caracteres)", fg="#4CAF50")
        else:
            self.length_indicator.config(text="✗ Longitud mínima (8+ caracteres)", fg="#f44336")
        
        # Mayúscula
        if re.search(r'[A-Z]', password):
            self.uppercase_indicator.config(text="✓ Al menos una mayúscula", fg="#4CAF50")
        else:
            self.uppercase_indicator.config(text="✗ Al menos una mayúscula", fg="#f44336")
        
        # Minúscula
        if re.search(r'[a-z]', password):
            self.lowercase_indicator.config(text="✓ Al menos una minúscula", fg="#4CAF50")
        else:
            self.lowercase_indicator.config(text="✗ Al menos una minúscula", fg="#f44336")
        
        # Número
        if re.search(r'[0-9]', password):
            self.number_indicator.config(text="✓ Al menos un número", fg="#4CAF50")
        else:
            self.number_indicator.config(text="✗ Al menos un número", fg="#f44336")
        
        # Carácter especial
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};:"\\|,.<>?]', password):
            self.special_indicator.config(text="✓ Al menos un carácter especial", fg="#4CAF50")
        else:
            self.special_indicator.config(text="✗ Al menos un carácter especial", fg="#f44336")
        
        # Sin espacios
        if ' ' not in password:
            self.space_indicator.config(text="✓ Sin espacios", fg="#4CAF50")
        else:
            self.space_indicator.config(text="✗ Sin espacios", fg="#f44336")
    
    def create_widgets(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')
        
        # Título
        title_label = tk.Label(
            main_frame, 
            text="Inicio de Sesión", 
            font=('Arial', 18, 'bold'),
            bg='#f0f0f0',
            fg='#333333'
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para campos de entrada
        input_frame = tk.Frame(main_frame, bg='#f0f0f0')
        input_frame.pack(pady=10)
        
        # Usuario
        user_label = tk.Label(
            input_frame, 
            text="Usuario:", 
            font=('Arial', 12),
            bg='#f0f0f0',
            anchor='w',
            width=15
        )
        user_label.grid(row=0, column=0, padx=5, pady=10, sticky='w')
        
        self.user_entry = tk.Entry(
            input_frame, 
            font=('Arial', 12),
            width=20
        )
        self.user_entry.grid(row=0, column=1, padx=5, pady=10)
        self.user_entry.focus()  # Focus al iniciar
        
        # Contraseña
        pass_label = tk.Label(
            input_frame, 
            text="Contraseña:", 
            font=('Arial', 12),
            bg='#f0f0f0',
            anchor='w',
            width=15
        )
        pass_label.grid(row=1, column=0, padx=5, pady=10, sticky='w')
        
        self.pass_entry = tk.Entry(
            input_frame, 
            font=('Arial', 12),
            width=20,
            show='*'  # Oculta la contraseña
        )
        self.pass_entry.grid(row=1, column=1, padx=5, pady=10)
        self.pass_entry.configure(highlightthickness=2, highlightbackground="#cccccc")
        
        # Bind eventos para verificar la contraseña en tiempo real
        self.pass_entry.bind('<KeyRelease>', self.check_password_strength)
        
        # Bind Enter key para login
        self.pass_entry.bind('<Return>', lambda event: self.login())
        
        # Frame para indicadores de contraseña
        indicator_frame = tk.Frame(main_frame, bg='#f0f0f0')
        indicator_frame.pack(pady=15, fill='x')
        
        # Título de requisitos
        req_title = tk.Label(
            indicator_frame,
            text="Requisitos de contraseña:",
            font=('Arial', 12, 'bold'),
            bg='#f0f0f0',
            fg='#333333',
            anchor='w'
        )
        req_title.pack(fill='x', pady=(0, 10))
        
        # Indicadores individuales
        self.length_indicator = tk.Label(
            indicator_frame,
            text="✗ Longitud mínima (8+ caracteres)",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.length_indicator.pack(fill='x', pady=2)
        
        self.uppercase_indicator = tk.Label(
            indicator_frame,
            text="✗ Al menos una mayúscula",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.uppercase_indicator.pack(fill='x', pady=2)
        
        self.lowercase_indicator = tk.Label(
            indicator_frame,
            text="✗ Al menos una minúscula",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.lowercase_indicator.pack(fill='x', pady=2)
        
        self.number_indicator = tk.Label(
            indicator_frame,
            text="✗ Al menos un número",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.number_indicator.pack(fill='x', pady=2)
        
        self.special_indicator = tk.Label(
            indicator_frame,
            text="✗ Al menos un carácter especial",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.special_indicator.pack(fill='x', pady=2)
        
        self.space_indicator = tk.Label(
            indicator_frame,
            text="✗ Sin espacios",
            font=('Arial', 10),
            bg='#f0f0f0',
            fg='#f44336',
            anchor='w'
        )
        self.space_indicator.pack(fill='x', pady=2)
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        login_btn = tk.Button(
            button_frame,
            text="Iniciar Sesión",
            font=('Arial', 12, 'bold'),
            bg='#4CAF50',
            fg='white',
            width=12,
            command=self.login
        )
        
        sigin_btn = tk.Button(
            button_frame,
            text="Registrarse",
            font=('Arial', 12, 'bold'),
            bg="#4C65AF",
            fg='white',
            width=12,
            command=self.signin
        )
        
        login_btn.pack(pady=5)
        sigin_btn.pack(pady=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="Limpiar",
            font=('Arial', 10),
            bg='#f44336',
            fg='white',
            width=10,
            command=self.clear_fields
        )
        clear_btn.pack(pady=5)
        
        # Información de usuarios demo
        info_frame = tk.Frame(main_frame, bg='#f0f0f0')
        info_frame.pack(pady=20)
        
        # Ejemplo de contraseña válida
        example_label = tk.Label(
            info_frame,
            text="Ejemplo de contraseña válida: Admin123!",
            font=('Arial', 9),
            bg='#f0f0f0',
            fg='#666666'
        )
        example_label.pack()
        
    def signin(self):
        """Registra un nuevo usuario con validación de contraseña segura"""
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Por favor, complete todos los campos")
            return
            
        if username in self.users:
            messagebox.showerror("Error", "El usuario ya existe")
            return
        
        # Validar la contraseña
        is_valid, errors = self.validate_password(password)
        if not is_valid:
            error_message = "\n".join(errors)
            messagebox.showerror("Contraseña no válida", f"La contraseña no cumple con los requisitos:\n\n{error_message}")
            return
        
        # Registrar nuevo usuario
        hashed_password = self.hash_password(password)
        self.users[username] = hashed_password

        if saveJson.guardar_diccionario(self.users, self.users_file):
            messagebox.showinfo("Éxito", f"Usuario {username} registrado correctamente")
            self.clear_fields()
        else:
            messagebox.showerror("Error", "Error al guardar el usuario")
    
    def login(self):
        """Verifica las credenciales del usuario"""
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Por favor, complete todos los campos")
            return
        
        # Verificar usuario y contraseña
        if username in self.users:
            hashed_password = self.hash_password(password)
            if self.users[username] == hashed_password:
                messagebox.showinfo("Éxito", f"¡Bienvenido, {username}!")
                self.open_dashboard(username)
            else:
                messagebox.showerror("Error", "Contraseña incorrecta")
        else:
            messagebox.showerror("Error", "Usuario no encontrado")
    
    def clear_fields(self):
        """Limpia los campos de entrada"""
        self.user_entry.delete(0, tk.END)
        self.pass_entry.delete(0, tk.END)
        self.user_entry.focus()
        
        # Restablecer indicadores
        self.check_password_strength()
    
    def open_dashboard(self, username):
        """Abre la ventana principal después del login exitoso"""
        # Cerrar ventana de login
        self.root.destroy()
        
        # Crear nueva ventana
        dashboard = tk.Tk()
        dashboard.title("Dashboard Principal")
        dashboard.geometry("600x400")
        dashboard.configure(bg='#ffffff')
        
        # Bienvenida
        welcome_label = tk.Label(
            dashboard,
            text=f"Bienvenido al Sistema, {username}!",
            font=('Arial', 16, 'bold'),
            bg='#ffffff',
            fg='#333333'
        )
        welcome_label.pack(pady=50)
        
        # Botón de salir
        logout_btn = tk.Button(
            dashboard,
            text="Cerrar Sesión",
            font=('Arial', 12),
            bg='#ff9800',
            fg='white',
            command=dashboard.quit
        )
        logout_btn.pack(pady=20)
        
        dashboard.mainloop()

def main():
    # Crear ventana principal
    root = tk.Tk()
    
    # Centrar ventana en la pantalla
    window_width = 500
    window_height = 650
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f'{window_width}x{window_height}+{x}+{y}')
    
    # Iniciar aplicación
    app = LoginApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()