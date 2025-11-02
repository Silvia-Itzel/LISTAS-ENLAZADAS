import tkinter as tk
from tkinter import simpledialog, messagebox

POSTRES = {
    "Brownie": ["Harina", "Huevo", "Chocolate", "Azúcar"],
    "Gelatina": ["Grenetina", "Agua", "Azúcar", "Colorante"],
    "Pastel": ["Harina", "Huevo", "Leche", "Mantequilla"]
}

# --- Funciones ---
def mostrar_ingredientes():
    postre = simpledialog.askstring("Buscar Postre", "Ingresa el nombre del postre:")
    if postre in POSTRES:
        ingredientes = "\n".join(POSTRES[postre])
        messagebox.showinfo("Ingredientes", f"Ingredientes de {postre}:\n{ingredientes}")
    else:
        messagebox.showerror("Error", "El postre no existe.")

def agregar_ingrediente():
    postre = simpledialog.askstring("Agregar Ingrediente", "Ingresa el nombre del postre:")
    if postre in POSTRES:
        ingr = simpledialog.askstring("Nuevo Ingrediente", "Ingresa el nuevo ingrediente:")
        POSTRES[postre].append(ingr)
        messagebox.showinfo("Éxito", f"Ingrediente agregado a {postre}.")
    else:
        messagebox.showerror("Error", "El postre no existe.")

def eliminar_ingrediente():
    postre = simpledialog.askstring("Eliminar Ingrediente", "Ingresa el nombre del postre:")
    if postre in POSTRES:
        ingr = simpledialog.askstring("Ingrediente", "Ingrediente a eliminar:")
        if ingr in POSTRES[postre]:
            POSTRES[postre].remove(ingr)
            messagebox.showinfo("Éxito", f"Ingrediente '{ingr}' eliminado de {postre}.")
        else:
            messagebox.showerror("Error", "Ese ingrediente no existe.")
    else:
        messagebox.showerror("Error", "El postre no existe.")

def alta_postre():
    postre = simpledialog.askstring("Nuevo Postre", "Nombre del nuevo postre:")
    if postre not in POSTRES:
        ingredientes = simpledialog.askstring("Ingredientes", "Ingresa los ingredientes separados por comas:")
        POSTRES[postre] = [i.strip() for i in ingredientes.split(",")]
        messagebox.showinfo("Éxito", f"Postre '{postre}' agregado correctamente.")
    else:
        messagebox.showerror("Error", "Ese postre ya existe.")

def baja_postre():
    postre = simpledialog.askstring("Eliminar Postre", "Nombre del postre a eliminar:")
    if postre in POSTRES:
        del POSTRES[postre]
        messagebox.showinfo("Éxito", f"Postre '{postre}' eliminado.")
    else:
        messagebox.showerror("Error", "El postre no existe.")

def eliminar_repetidos():
    for postre in POSTRES:
        POSTRES[postre] = list(set(POSTRES[postre]))
    messagebox.showinfo("Repetidos eliminados", "Se eliminaron ingredientes repetidos en todos los postres.")

# --- Interfaz gráfica ---
ventana = tk.Tk()
ventana.title("Lista de Postres 🍰")
ventana.geometry("400x400")

tk.Label(ventana, text="GESTIÓN DE POSTRES", font=("Arial", 14, "bold")).pack(pady=10)

tk.Button(ventana, text="Mostrar Ingredientes", command=mostrar_ingredientes).pack(pady=5)
tk.Button(ventana, text="Agregar Ingrediente", command=agregar_ingrediente).pack(pady=5)
tk.Button(ventana, text="Eliminar Ingrediente", command=eliminar_ingrediente).pack(pady=5)
tk.Button(ventana, text="Dar de Alta Postre", command=alta_postre).pack(pady=5)
tk.Button(ventana, text="Dar de Baja Postre", command=baja_postre).pack(pady=5)
tk.Button(ventana, text="Eliminar Repetidos", command=eliminar_repetidos).pack(pady=5)

ventana.mainloop()
