import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

ventana = tk.Tk()
ventana.title("Reventa de Maquillaje")

ANCHO, ALTO = 900, 700
pant_ancho = ventana.winfo_screenwidth()
pant_alto = ventana.winfo_screenheight()
x = (pant_ancho // 2) - (ANCHO // 2)
y = (pant_alto // 2) - (ALTO // 2)
ventana.geometry(f"{ANCHO}x{ALTO}+{x}+{y}")
ventana.configure(bg="white")

# ARREGLO DE PRODUCTOS (8 productos) 
# Estructura: [Nombre, Marca, Precio (string)]
carrito = []
productos = [
    ["Polvo matificante", "Pink Up", "115"],
    ["Gloss", "Italia Deluxe", "60"],
    ["Delineador de ojos", "Prosa", "37"],
    ["Labial", "Pink Up", "49"],
    ["Rizador de pestañas", "Princessa", "36"],
    ["Polvo traslúcido", "Pink Up", "110"],
    ["Labial semi mate", "Italia Deluxe", "48"],
    ["Aceite para pestañas", "Prosa", "60"]
]

# Barra superior (solo hamburguesa)
barra_superior = tk.Frame(ventana, bg="#f7d4e7", height=56)
barra_superior.pack(fill="x")

btn_hamburguesa = tk.Button(barra_superior, text="☰", width=3)
btn_hamburguesa.pack(side="left", padx=12, pady=8)

# Menu superior (oculto al inicio) 
menu_superior = tk.Frame(ventana, bg="#ffe8f3")
menu_superior.pack_forget()

btn_menu_login = tk.Button(menu_superior, text="Login", width=12)
btn_menu_catalogo = tk.Button(menu_superior, text="Catálogo", width=12)
btn_menu_compras = tk.Button(menu_superior, text="Compras", width=12)
btn_menu_historial = tk.Button(menu_superior, text="Historial", width=12)
btn_menu_soporte = tk.Button(menu_superior, text="Soporte", width=12)

btn_menu_login.pack(side="left", padx=6, pady=8)
btn_menu_catalogo.pack(side="left", padx=6, pady=8)
btn_menu_compras.pack(side="left", padx=6, pady=8)
btn_menu_historial.pack(side="left", padx=6, pady=8)
btn_menu_soporte.pack(side="left", padx=6, pady=8)

menu_visible = False

def toggle_menu():
    global menu_visible
    if menu_visible:
        menu_superior.pack_forget()
        menu_visible = False
    else:
        menu_superior.pack(fill="x")
        menu_visible = True

btn_hamburguesa.configure(command=toggle_menu)

# Scroll + marco principal (contenido)
contenedor_scroll = tk.Frame(ventana)
contenedor_scroll.pack(fill="both", expand=True)

canvas = tk.Canvas(contenedor_scroll, bg="white")
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(contenedor_scroll, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)
canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

frame_principal = tk.Frame(canvas, bg="white")
canvas.create_window((0, 0), window=frame_principal, anchor="nw")

# Frames internos (usar pack_forget para ocultar)
frame_inicio = tk.Frame(frame_principal, bg="white")
frame_login = tk.Frame(frame_principal, bg="white")
frame_menu_login = tk.Frame(frame_principal, bg="white")
frame_info = tk.Frame(frame_principal, bg="white")
frame_contacto = tk.Frame(frame_principal, bg="white")
frame_catalogo = tk.Frame(frame_principal, bg="white")
frame_compras = tk.Frame(frame_principal, bg="white")
frame_historial = tk.Frame(frame_principal, bg="white")
frame_soporte = tk.Frame(frame_principal, bg="white")
frame_recuperar = tk.Frame(frame_principal, bg="white")

# Utility: limpiar frames (sin usar for)
def limpiar_frames():
    frame_inicio.pack_forget()
    frame_login.pack_forget()
    frame_menu_login.pack_forget()
    frame_info.pack_forget()
    frame_contacto.pack_forget()
    frame_catalogo.pack_forget()
    frame_compras.pack_forget()
    frame_historial.pack_forget()
    frame_soporte.pack_forget()
    frame_recuperar.pack_forget()

# Funciones de navegación y control de acceso
def mostrar_login():
    limpiar_frames()
    frame_login.pack(fill="both", expand=True)

def mostrar_menu_login():
    limpiar_frames()
    frame_menu_login.pack(fill="both", expand=True)

def abrir_info():
    limpiar_frames()
    frame_info.pack(fill="both", expand=True)

def abrir_contacto():
    limpiar_frames()
    frame_contacto.pack(fill="both", expand=True)

def abrir_catalogo():
    limpiar_frames()
    frame_catalogo.pack(fill="both", expand=True)
    actualizar_catalogo()

# --- FUNCIONES MODIFICADAS Y AÑADIDAS ---

def abrir_compras():
    """Muestra el frame de Compras y actualiza su contenido."""
    limpiar_frames()
    frame_compras.pack(fill="both", expand=True)
    actualizar_compras() # Llama a la nueva función

def abrir_historial():
    limpiar_frames()
    frame_historial.pack(fill="both", expand=True)

def abrir_soporte():
    limpiar_frames()
    frame_soporte.pack(fill="both", expand=True)

def cerrar_aplicacion():
    ventana.destroy()

# Asignar botones del menú superior 
btn_menu_login.configure(command=mostrar_login)
btn_menu_catalogo.configure(command=abrir_catalogo)
btn_menu_compras.configure(command=abrir_compras)
btn_menu_historial.configure(command=abrir_historial)
btn_menu_soporte.configure(command=abrir_soporte)

# Inicialmente desactivar botones del menú hasta login con usuario/contra
btn_menu_login.configure(state="disabled")
btn_menu_catalogo.configure(state="disabled")
btn_menu_compras.configure(state="disabled")
btn_menu_historial.configure(state="disabled")
btn_menu_soporte.configure(state="disabled")

def activar_menu():
    btn_menu_login.configure(state="normal")
    btn_menu_catalogo.configure(state="normal")
    btn_menu_compras.configure(state="normal")
    btn_menu_historial.configure(state="normal")
    btn_menu_soporte.configure(state="normal")

def desactivar_menu():
    btn_menu_login.configure(state="disabled")
    btn_menu_catalogo.configure(state="disabled")
    btn_menu_compras.configure(state="disabled")
    btn_menu_historial.configure(state="disabled")
    btn_menu_soporte.configure(state="disabled")

# PANTALLA DE INICIO
try:
    img = Image.open("logo.png") 
    img = img.resize((250, 250))   
    imagen_inicio = ImageTk.PhotoImage(img)

    label_imagen = tk.Label(frame_inicio, image=imagen_inicio, bg="white")
    label_imagen.image = imagen_inicio
    label_imagen.pack(pady=10)

except Exception as e:
    # Se añade un marcador visual si no se encuentra la imagen para evitar un error fatal.
    tk.Label(frame_inicio, text="[FALTA IMAGEN logo.png]", bg="red", fg="white").pack(pady=10)


tk.Label(frame_inicio, text="Bienvenido a Fresita Makeup", bg="white",
         font=("Arial", 22)).pack(pady=10)

tk.Label(frame_inicio, text="Nuestra misión: ofrecer maquillaje accesible, de calidad y tendencia, brindando una experiencia confiable y creativa.",
         bg="white", wraplength=600, justify="center").pack(pady=5)

tk.Label(frame_inicio, text="Nuestra visión: ser un emprendimiento juvenil sólido e inspirador que motive a otros jóvenes a perseguir sus sueños.",
         bg="white", wraplength=600, justify="center").pack(pady=5)

tk.Label(frame_inicio, text="Contacto: contacto@fresitamakeup.com", bg="white").pack(pady=5)
tk.Label(frame_inicio, text="Ubicación: CBT-260", bg="white").pack(pady=5)

tk.Button(frame_inicio, text="Continuar", width=20,
           command=mostrar_login).pack(pady=20)

# LOGIN - contenido
tk.Label(frame_login, text="Iniciar Sesión", bg="white",
         font=("Arial", 18)).pack(pady=(20,10))

lbl_usuario = tk.Label(frame_login, text="Usuario:", bg="white")
lbl_usuario.pack()
entrada_usuario = tk.Entry(frame_login, width=40)
entrada_usuario.pack(pady=4)

lbl_contra = tk.Label(frame_login, text="Contraseña:", bg="white")
lbl_contra.pack()
entrada_contra = tk.Entry(frame_login, width=40, show="*")
entrada_contra.pack(pady=4)

def boton_login_tradicional():
    usuario = entrada_usuario.get().strip()
    contra = entrada_contra.get().strip()
    if usuario == "kim" and contra == "123":
        activar_menu()
        mostrar_menu_login()
    else:
        messagebox.showerror("Error de inicio de sesión", "Usuario o contraseña incorrectos.")

tk.Button(frame_login, text="Iniciar sesión", width=20, command=boton_login_tradicional).pack(pady=8)

tk.Label(frame_login, text="—  Iniciar sesión con redes sociales  —", bg="white").pack(pady=10)

tk.Button(frame_login, text="Iniciar sesión con Google", width=30,
           command=lambda: boton_login_social("Google")).pack(pady=6)

tk.Button(frame_login, text="Iniciar sesión con Facebook", width=30,
           command=lambda: boton_login_social("Facebook")).pack(pady=6)

tk.Button(frame_login, text="¿Olvidaste tu contraseña?", fg="blue", bg="white",
           command=lambda: mostrar_recuperar()).pack(pady=14)


mensaje_error_login = tk.Label(frame_login, text="", fg="red", bg="white")
mensaje_error_login.pack()

def boton_login_social(provider):
    activar_menu()
    mostrar_menu_login()

# RECUPERAR CONTRASEÑA (sin uso, se mantiene para integridad)
tk.Label(frame_recuperar, text="Recuperar contraseña", bg="white",
         font=("Arial", 18)).pack(pady=(20,10))
tk.Label(frame_recuperar, text="Nuevo usuario:", bg="white").pack()
entrada_usuario_nuevo = tk.Entry(frame_recuperar, width=40)
entrada_usuario_nuevo.pack(pady=4)
tk.Label(frame_recuperar, text="Nueva contraseña:", bg="white").pack()
entrada_contra_nueva = tk.Entry(frame_recuperar, width=40, show="*")
entrada_contra_nueva.pack(pady=4)

def mostrar_recuperar():
    limpiar_frames()
    frame_recuperar.pack(fill="both", expand=True)

def guardar_nueva_contraseña():
    nuevo_usuario = entrada_usuario_nuevo.get().strip()
    nueva_contra = entrada_contra_nueva.get().strip()

    entrada_usuario.delete(0, tk.END)
    entrada_contra.delete(0, tk.END)

    entrada_usuario.insert(0, nuevo_usuario)
    entrada_contra.insert(0, nueva_contra)

    messagebox.showinfo("Éxito", "La contraseña fue actualizada correctamente.")

    mostrar_login()

tk.Button(frame_recuperar, text="Guardar", width=20, command=guardar_nueva_contraseña).pack(pady=10)
tk.Button(frame_recuperar, text="Volver", width=12, command=mostrar_login).pack(pady=6)

# frame_menu_login
tk.Label(frame_menu_login, text="Bienvenido a fresita Makeup", bg="white", font=("Arial", 20)).pack(pady=18)
tk.Button(frame_menu_login, text="Información", width=20, command=abrir_info).pack(pady=6)
tk.Button(frame_menu_login, text="Contacto", width=20, command=abrir_contacto).pack(pady=6)
tk.Button(frame_menu_login, text="Cerrar sesión", width=20, command=lambda: (desactivar_menu(), mostrar_login())).pack(pady=12)

# frame_info
tk.Label(frame_info, text="Información de la empresa", bg="white", font=("Arial", 16)).pack(pady=18)

tk.Label(frame_info,
          text="Nuestra misión: ofrecer maquillaje accesible, de calidad y tendencia, "
               "brindando una experiencia confiable y creativa.",
          bg="white", wraplength=600, justify="left").pack(pady=10)

tk.Label(frame_info,
          text="Nuestra visión: ser un emprendimiento juvenil sólido e inspirador que motive "
               "a otros jóvenes a perseguir sus sueños.",
          bg="white", wraplength=600, justify="left").pack(pady=10)

tk.Button(frame_info, text="Volver", command=mostrar_menu_login).pack(pady=10)

# frame_contacto
tk.Label(frame_contacto, text="Contacto de la empresa", bg="white", font=("Arial", 16)).pack(pady=8)

tk.Label(
    frame_contacto,
    text="Dirección: CBT-260\n"
         "Teléfono: 2212-7860-00\n"
         "Correo electrónico: contacto@fresitamakeup.com\n"
         "Código postal: 72480",
    bg="white", justify="left"
).pack(pady=6)

tk.Button(frame_contacto, text="Volver", command=mostrar_menu_login).pack(pady=10)

# CATALOGO - contenedor y tarjetas 
tk.Label(frame_catalogo, text="Catálogo de productos", bg="white", font=("Arial", 18)).pack(pady=14)

contenedor_catalogo = tk.Frame(frame_catalogo, bg="white")
contenedor_catalogo.pack(fill="both", expand=True, padx=20, pady=(0,20))

# --- FUNCIÓN DE AGREGAR AL CARRITO MODIFICADA ---
def agregar_carrito(ind):
    """Agrega un producto del arreglo 'productos' al carrito."""
    if 0 <= ind < len(productos):
        # Guardamos el producto completo (Nombre, Marca, Precio) en el carrito
        producto_a_agregar = productos[ind]
        carrito.append(producto_a_agregar)
        
        # Notificar y mostrar la pantalla de compras automáticamente
        messagebox.showinfo("Agregado", f"{producto_a_agregar[0]} fue agregado al carrito.")
        abrir_compras() 
    else:
        messagebox.showerror("Error", "Índice de producto no válido.")


def crear_tarjeta(i):
    if i >= len(productos):
        return

    nombre = productos[i][0]
    marca = productos[i][1]
    precio = productos[i][2]

    tarjeta = tk.Frame(contenedor_catalogo, bd=1, relief="ridge", padx=12, pady=10, bg="#fff7fb")
    tarjeta.pack(fill="x", pady=8)

    tk.Label(tarjeta, text=f"Producto: {nombre}", anchor="w", bg="#fff7fb",
              font=("Arial", 12, "bold")).pack(anchor="w")
    tk.Label(tarjeta, text=f"Marca: {marca}", anchor="w", bg="#fff7fb").pack(anchor="w")
    tk.Label(tarjeta, text=f"Precio: ${precio}", anchor="w", bg="#fff7fb").pack(anchor="w")

    # AGREGAR AL CARRITO 
    btn_agregar = tk.Button(tarjeta, text="+ Agregar", bg="#c0392b", fg="white",
                             width=10, command=lambda ind=i: agregar_carrito(ind))
    btn_agregar.pack(anchor="e", pady=6)

    # LLAMADA RECURSIVA
    crear_tarjeta(i + 1)
    
def actualizar_catalogo():
    childs = contenedor_catalogo.winfo_children()
    while len(childs) > 0:
        childs[0].destroy()
        childs = contenedor_catalogo.winfo_children()
    crear_tarjeta(0)

tk.Button(frame_catalogo, text="Volver", command=mostrar_menu_login).pack(pady=8)

# --- COMPRAS / HISTORIAL / SOPORTE ---
# Contenedor específico para la lista de productos en Compras
contenedor_compras_lista = tk.Frame(frame_compras, bg="white")

def eliminar_producto(index):
    """Elimina un producto del carrito por su índice y actualiza la vista."""
    if 0 <= index < len(carrito):
        nombre_eliminado = carrito[index][0]
        del carrito[index]
        messagebox.showinfo("Eliminado", f"El producto {nombre_eliminado} fue eliminado del carrito.")
        actualizar_compras() # Llama a la función para refrescar la vista
    else:
        messagebox.showerror("Error", "Índice de eliminación no válido.")

def actualizar_compras():
    """Limpia el contenedor de la lista de compras y genera la vista actual del carrito."""
    # Limpiar contenido anterior
    for widget in contenedor_compras_lista.winfo_children():
        widget.destroy()

    if not carrito:
        tk.Label(contenedor_compras_lista, text="Tu carrito de compras está vacío.",
                 bg="white", font=("Arial", 12)).pack(pady=20)
        return

    total_acumulado = 0.0
    
    # Crear la vista de los productos en el carrito
    for i, producto in enumerate(carrito):
        nombre, marca, precio_str = producto
        precio = float(precio_str)
        total_acumulado += precio
        
        tarjeta_compra = tk.Frame(contenedor_compras_lista, bd=1, relief="groove", padx=10, pady=6, bg="#e0f7fa")
        tarjeta_compra.pack(fill="x", pady=5)
        
        # Información del producto (Nombre, Marca, Precio)
        tk.Label(tarjeta_compra, text=f"{nombre} ({marca}) - ${precio_str}", anchor="w", 
                 bg="#e0f7fa", font=("Arial", 11)).pack(side="left", padx=5)

        # Botón para eliminar el producto
        # Usamos lambda para pasar el índice del producto en el carrito
        btn_eliminar = tk.Button(tarjeta_compra, text="Eliminar", bg="#95a5a6", fg="white",
                                 command=lambda index=i: eliminar_producto(index))
        btn_eliminar.pack(side="right", padx=5)

    # Mostrar el total al final
    tk.Label(contenedor_compras_lista, text="---", bg="white").pack(fill="x", pady=5)
    tk.Label(contenedor_compras_lista, text=f"Total: ${total_acumulado:.2f}",
             bg="white", font=("Arial", 14, "bold"), fg="#2ecc71").pack(pady=(0, 10))


tk.Label(frame_compras, text="🛍️ Proceso de Compra", bg="white", font=("Arial", 16)).pack(pady=14)
contenedor_compras_lista.pack(fill="both", expand=True, padx=20) # Empaquetar el contenedor de la lista

tk.Button(frame_compras, text="Finalizar Compra", width=20, bg="#2ecc71", fg="white").pack(pady=10) # Botón de acción principal
tk.Button(frame_compras, text="Volver al Menú", command=mostrar_menu_login).pack(pady=8)


tk.Label(frame_historial, text="Historial", bg="white", font=("Arial", 16)).pack(pady=14)
tk.Button(frame_historial, text="Volver", command=mostrar_menu_login).pack(pady=8)

tk.Label(frame_soporte, text="Soporte", bg="white", font=("Arial", 16)).pack(pady=14)
tk.Button(frame_soporte, text="Volver", command=mostrar_menu_login).pack(pady=8)

# Inicio: mostrar pantalla de inicio
limpiar_frames()
frame_inicio.pack(fill="both", expand=True)

ventana.mainloop()