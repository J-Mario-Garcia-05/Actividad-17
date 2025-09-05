import tkinter as tk

ventana = tk.Tk()
ventana.config(bg="light blue")
ventana.title("Calculadora")
ventana.iconbitmap("Calculadora.ico")
ventana.geometry("475x400")
ventana.resizable(False, False)

numero1 = tk.Label(ventana, text="Ingrese un número:", font=("Arial", 15, "bold"), fg="blue", bg="light blue")
numero1.grid(row=0, column=0, padx=5, pady=5)

num1 = tk.Entry(ventana, font=("Arial", 15, "bold italic"))
num1.grid(row=0, column=1, padx=5, pady=5)

numero2 = tk.Label(ventana, text="Ingrese otro número:", font=("Arial", 15, "bold"), fg="blue", bg="light blue")
numero2.grid(row=1, column=0, padx=5, pady=5)

num2 = tk.Entry(ventana, font=("Arial", 15, "bold italic"))
num2.grid(row=1, column=1, padx=5, pady=5)

resultado = tk.Label(ventana, text=f"Resultado:", font=("Arial", 20, "bold"), fg="green", bg="light blue")
resultado.grid(row=2, column=0, columnspan=2, pady=10)


def verificar_entrada():
    if num1.get() == "" or num2.get() == "":
        resultado.config(text="No hay datos suficientes", font=("Arial", 15, "bold"), fg="red")
        ventana.after(1000, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))
        return False
    return True


def limpiar():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    resultado.config(text=f"Resultado:", font=("Arial", 20, "bold"), fg="green")


def sumar():
    if not verificar_entrada(): return
    try:
        n1 = float(num1.get())
        n2 = float(num2.get())
        resultado.config(text=f"Resultado: {n1 + n2}", font=("Arial", 20, "bold"), fg="green")
    except ValueError:
        resultado.config(text="Error: ingrese solo números", font=("Arial", 15, "bold"), fg="red")
        ventana.after(1200, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))


def restar():
    if not verificar_entrada(): return
    try:
        n1 = float(num1.get())
        n2 = float(num2.get())
        resultado.config(text=f"Resultado: {n1 - n2}", font=("Arial", 20, "bold"), fg="green")
    except ValueError:
        resultado.config(text="Error: ingrese solo números", font=("Arial", 12, "bold"), fg="red")
        ventana.after(1200, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))


def dividir():
    if not verificar_entrada(): return
    try:
        n1 = float(num1.get())
        n2 = float(num2.get())
        if n2 == 0:
            resultado.config(text="Error: división entre 0", font=("Arial", 12, "bold"), fg="red")
            ventana.after(1200, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))
        else:
            resultado.config(text=f"Resultado: {n1 / n2}", font=("Arial", 20, "bold"), fg="green")
    except ValueError:
        resultado.config(text="Error: ingrese solo números", font=("Arial", 12, "bold"), fg="red")
        ventana.after(1200, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))


def multiplicar():
    if not verificar_entrada(): return
    try:
        n1 = float(num1.get())
        n2 = float(num2.get())
        resultado.config(text=f"Resultado: {n1 * n2}", font=("Arial", 20, "bold"), fg="green")
    except ValueError:
        resultado.config(text="Error: ingrese solo números", font=("Arial", 12, "bold"), fg="red")
        ventana.after(1200, lambda: resultado.config(text="Resultado:", font=("Arial", 20, "bold"), fg="green"))


boton_sumar = tk.Button(ventana, text="SUMAR", font=("Arial", 15, "bold"), fg="black", command=sumar, bg="#d4f7d4",
                        activebackground="#a8e6a1")
boton_sumar.grid(row=4, column=0, padx=5, pady=5)

boton_restar = tk.Button(ventana, text="RESTAR", font=("Arial", 15, "bold"), command=restar, bg="#d4f7d4",
                         activebackground="#a8e6a1")
boton_restar.grid(row=4, column=1, padx=5, pady=5)

boton_dividir = tk.Button(ventana, text="DIVIDIR", font=("Arial", 15, "bold"), command=dividir, bg="#d4f7d4",
                          activebackground="#a8e6a1")
boton_dividir.grid(row=5, column=0, padx=5, pady=5)

boton_multiplicar = tk.Button(ventana, text="MULTIPLICAR", font=("Arial", 15, "bold"), command=multiplicar,
                              bg="#d4f7d4", activebackground="#a8e6a1")
boton_multiplicar.grid(row=5, column=1, padx=5, pady=5)

boton_limpiar = tk.Button(ventana, text="LIMPIAR", font=("Arial", 15, "bold italic"), fg="red", command=limpiar,
                          bg="#f5b7b1", activebackground="#ec7063")
boton_limpiar.grid(row=6, column=0, pady=10)

boton_salir = tk.Button(ventana, text="SALIR", font=("Arial", 15, "bold italic"), fg="red", command=ventana.quit,
                        bg="#f5b7b1", activebackground="#ec7063")
boton_salir.grid(row=6, column=1, pady=10)

ventana.mainloop()
