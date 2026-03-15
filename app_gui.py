import tkinter as tk
from tkinter import messagebox


# --- Funciones de Eventos ---

def agregar_dato():
    """
    Toma el texto del campo de entrada y lo agrega a la lista.
    Si el campo está vacío, muestra una advertencia.
    """
    dato = entrada_texto.get()  # Obtener la información ingresada
    if dato:
        lista_datos.insert(tk.END, dato)  # Insertar al final de la lista
        entrada_texto.delete(0, tk.END)  # Limpiar el campo de texto tras agregar
    else:
        # Manejo de error básico
        messagebox.showwarning("Campo vacío", "Por favor, ingrese la información del equipo.")


def limpiar_informacion():
    """
    Borra el elemento seleccionado en la lista.
    Si no hay nada seleccionado, limpia tanto el campo de texto como toda la lista.
    """
    seleccion = lista_datos.curselection()  # Obtiene el índice del elemento seleccionado

    if seleccion:
        lista_datos.delete(seleccion)  # Borra solo el seleccionado
    else:
        # Borra toda la información si no hay selección específica
        entrada_texto.delete(0, tk.END)
        lista_datos.delete(0, tk.END)


# --- Configuración de la Ventana Principal ---

ventana = tk.Tk()
ventana.title("K-Tech Solutions - Registro de Equipos")
ventana.geometry("400x380")  # Ancho x Alto
ventana.config(padx=20, pady=20)  # Márgenes internos

# --- Creación y Disposición de Componentes (GUI) ---

# 1. Etiqueta descriptiva
etiqueta_instruccion = tk.Label(ventana, text="Ingrese el equipo y/o problema a registrar:", font=("Helvetica", 10))
etiqueta_instruccion.pack(pady=(0, 5))

# 2. Campo de texto para ingresar datos
entrada_texto = tk.Entry(ventana, width=45, font=("Helvetica", 10))
entrada_texto.pack(pady=5)

# Marco (Frame) para agrupar los botones horizontalmente
marco_botones = tk.Frame(ventana)
marco_botones.pack(pady=10)

# 3. Botón Agregar
boton_agregar = tk.Button(marco_botones, text="Agregar", command=agregar_dato,
                          width=15, bg="#4CAF50", fg="white", font=("Helvetica", 9, "bold"))
boton_agregar.grid(row=0, column=0, padx=10)

# 4. Botón Limpiar
boton_limpiar = tk.Button(marco_botones, text="Limpiar", command=limpiar_informacion,
                          width=15, bg="#f44336", fg="white", font=("Helvetica", 9, "bold"))
boton_limpiar.grid(row=0, column=1, padx=10)

# 5. Etiqueta para la lista
etiqueta_lista = tk.Label(ventana, text="Trabajos Pendientes:", font=("Helvetica", 10, "bold"))
etiqueta_lista.pack(pady=(15, 5), anchor="w")

# 6. Lista para mostrar los datos ingresados
lista_datos = tk.Listbox(ventana, width=50, height=10, font=("Helvetica", 10))
lista_datos.pack(pady=5)

# --- Ejecución de la Aplicación ---
# Inicia el bucle principal que escucha los eventos (clics, teclado)
ventana.mainloop()