import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("550x600")

numero1 = tk.Label(ventana, text="Ingrese un número:", font=("Arial", 15, "bold"), fg="blue")
numero1.pack(padx=5,pady=5)

num1 = tk.Entry(ventana, font=("Arial", 15, "bold italic"))
num1.pack(pady=5)

numero2 = tk.Label(ventana, text="Ingrese otro número:", font=("Arial", 15, "bold"), fg="blue")
numero2.pack(pady=5)

num2 = tk.Entry(ventana, font=("Arial", 15, "bold italic"))
num2.pack(pady=5)

resultado = tk.Label(ventana, text=f"Resultado:", font=("Arial", 20, "bold"), fg="red")
resultado.pack(padx=1, pady=5)

def sumar():
    n1 = int(num1.get())
    n2 = int(num2.get())
    resultado.config(text=f"Resultado: {n1 + n2}")

def restar():
    n1 = int(num1.get())
    n2 = int(num2.get())
    resultado.config(text=f"Resultado: {n1 - n2}")

def dividir():
    n1 = int(num1.get())
    n2 = int(num2.get())
    resultado.config(text=f"Resultado: {n1 / n2}")

def multiplicar():
    n1 = int(num1.get())
    n2 = int(num2.get())
    resultado.config(text=f"Resultado: {n1 * n2}")

def limpiar():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    resultado.config(text="Resultado:")

boton_sumar = tk.Button(ventana, text="Sumar", font=("Arial", 15, "bold"), disabledforeground="gray", fg="black", command=sumar)
boton_sumar.pack(pady=5)

boton_restar = tk.Button(ventana, text="Restar", font=("Arial", 15, "bold"), command=restar)
boton_restar.pack(pady=5)

boton_dividir = tk.Button(ventana, text="Dividir", font=("Arial", 15, "bold"), command=dividir)
boton_dividir.pack(pady=5)

boton_multiplicar = tk.Button(ventana, text="Multiplicar", font=("Arial", 15, "bold"), command=multiplicar)
boton_multiplicar.pack(pady=5)

boton_limpiar = tk.Button(ventana, text="Limpiar", font=("Arial", 15, "bold italic"), fg="red", command=limpiar)
boton_limpiar.pack(pady=5)

boton_salir = tk.Button(ventana, text="Salir", font=("Arial", 15, "bold italic"), fg="lightblue", command=ventana.quit)
boton_salir.pack(pady=5)

ventana.mainloop()