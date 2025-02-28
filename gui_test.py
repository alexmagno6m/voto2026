import tkinter as tk

# Crear ventana
root = tk.Tk()

# Crear LabelFrame
label_frame = tk.LabelFrame(root, text="Mi LabelFrame")

# Agregar elementos al LabelFrame
tk.Label(label_frame, text="Elemento 1").pack()
tk.Label(label_frame, text="Elemento 2").pack()

# Mostrar LabelFrame en la ventana
label_frame.pack()

# Deshabilitar LabelFrame
for child in label_frame.winfo_children():
    child.config(state='disabled')

# Iniciar la ventana principal
root.mainloop()