import tkinter as tk

# Variables
tiempo_total = 0
tiempo_movimiento = 0
tiempo_detenido = 0

estado = "detenido"
iniciado = False

tarifa_movimiento = 0.25
tarifa_detenido = 0.15


def actualizar():
    global tiempo_total
    global tiempo_movimiento
    global tiempo_detenido

    if iniciado:

        tiempo_total += 1

        if estado == "movimiento":
            tiempo_movimiento += 1

        elif estado == "detenido":
            tiempo_detenido += 1

        contador.config(text=f"{tiempo_total} s")
        estado_label.config(text=estado)

        ventana.after(1000, actualizar)


def iniciar():
    global iniciado
    global estado

    if iniciado:
        return

    iniciado = True
    estado = "movimiento"

    actualizar()


def parar():
    global estado

    if iniciado:
        estado = "detenido"
        estado_label.config(text=estado)


def continuar():
    global estado

    if iniciado:
        estado = "movimiento"
        estado_label.config(text=estado)


def terminar():
    global iniciado

    iniciado = False

    costo_mov = tiempo_movimiento * tarifa_movimiento
    costo_det = tiempo_detenido * tarifa_detenido

    total = costo_mov + costo_det

    resultado.config(
        text=f"Movimiento: {tiempo_movimiento} s\n"
             f"Detenido: {tiempo_detenido} s\n"
             f"TOTAL: S/ {total:.2f}"
    )


# Ventana
ventana = tk.Tk()
ventana.title("Taxímetro")
ventana.geometry("400x350")

titulo = tk.Label(
    ventana,
    text="🚕 TAXÍMETRO",
    font=("Arial", 18)
)
titulo.pack(pady=10)

contador = tk.Label(
    ventana,
    text="0 s",
    font=("Arial", 30)
)
contador.pack()

estado_label = tk.Label(
    ventana,
    text="detenido",
    font=("Arial", 14)
)
estado_label.pack(pady=10)

tk.Button(
    ventana,
    text="Iniciar",
    command=iniciar
).pack(pady=5)

tk.Button(
    ventana,
    text="Parar",
    command=parar
).pack(pady=5)

tk.Button(
    ventana,
    text="Continuar",
    command=continuar
).pack(pady=5)

tk.Button(
    ventana,
    text="Terminar",
    command=terminar
).pack(pady=5)

resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 12)
)
resultado.pack(pady=20)

ventana.mainloop()