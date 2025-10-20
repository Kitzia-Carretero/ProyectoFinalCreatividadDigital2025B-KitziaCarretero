import tkinter as tk

#tkinter es una biblioteca estándar de Python para crear interfaces gráficas de usuario (GUI).

#Widgets básicos de tkinter: Etiqueta (Label), Botón (Button), Entrada de texto (Entry), Cuadro de texto (Text),
# 

#Instancia de la ventana principal
ventana = tk.Tk()

## Configuración de la ventana
ventana.title("Mi Ventana")
ventana.geometry("400x300")

#Creacion de una etiqueta
etiqueta = tk.Label(ventana, text="¡Hola, Mundo!")
etiqueta.pack()

#Creacion de un boton
boton = tk.Button(ventana, text="Haz clic aqui")
boton.pack()

#Creacion de entrada de texto
entrada = tk.Entry(ventana)
entrada.pack()

#Creacion cuadro de texto multiples lineas
cuadro_texto = tk.Text(ventana, height=5, width=30)
cuadro_texto.pack()

#Creacion de una barra de progreso
barra_progreso = tk.Scale(ventana, from_=0, to=100, orient=tk.HORIZONTAL)
barra_progreso.pack()

#Creacion de una casilla de verificacion
casilla = tk.Checkbutton(ventana, text="Acepto los términos y condiciones")
casilla.pack()

#Creacion de un boton de radio
var_opcion = tk.StringVar()
boton_radio1 = tk.Radiobutton(ventana, text="Opción 1", variable=var_opcion, value="1")
boton_radio1.pack()

#Ejecucion del bucle principal de la ventana
ventana.mainloop()