import tkinter as tk
ventana = tk.Tk()
ventana.title("CALCULADORA DE EDAD")
label2=tk.Label(ventana,text="el año actual es 2025")
label2.grid(row=0, column=4, padx=10, pady=10)

año_de_nacimiento=tk.Label(ventana,text="ingrese su año de nacimiento")
año_de_nacimiento.grid(row=1, column=4, padx=10, pady=10)

entrada1 = tk.Entry(ventana)
entrada1.grid(row=3, column=4, padx=10, pady=10)

resultado=tk.Label(ventana)
resultado.grid(row=4, column=4, columnspan=2, pady=10)

def boton_calcular_edad():
    n1=int(entrada1.get())
    resultado.config(text=f"tu edad es: {2025 - n1}")
    if  0>= n1:
        resultado.config(text="ingrese un numero valido") 
    
tk.Button(ventana,text="calcular edad ",command=boton_calcular_edad).grid(row=5, column=4, padx=10, pady=10)
ventana.mainloop()
