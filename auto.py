import tkinter as tk
from tkinter import messagebox
import threading
import time
import pynput
from pynput.mouse import Button, Controller as MouseController
from pynput import keyboard, mouse

mouse_controller = MouseController()
clicking = False
listener_keyboard = None
listener_mouse = None

# Botones del mouse compatibles
mouse_buttons = {
    'Left Button': Button.left,
    'Right Button': Button.right,
    'Middle Button': Button.middle,
    'Mouse  (Back)': Button,
    'Mouse X2 X1(Forward)': Button
}

def start_autoclicking(cps, activation_key, stop_key, button):
    global clicking, listener_keyboard, listener_mouse

    interval = 1.0 / cps

    def on_press(key):
        global clicking
        if str(key) == activation_key and not clicking:
            clicking = True
            threading.Thread(target=click_loop).start()

        elif str(key) == stop_key and clicking:
            clicking = False

    def on_release(key):
        if str(key) == activation_key:
            # Al soltar la tecla, se detiene
            global clicking
            clicking = False

    def click_loop():
        while clicking:
            mouse_controller.click(button)
            time.sleep(interval)

    # Inicia listeners
    listener_keyboard = keyboard.Listener(on_press=on_press, on_release=on_release)
    listener_keyboard.start()

def validate_and_start():
    try:
        cps = float(entry_cps.get())
        if cps <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa un número válido de clics por segundo.")
        return

    selected_button = mouse_buttons.get(button_var.get())
    activation_key = entry_key.get().strip()
    stop_key = entry_stop.get().strip()

    if not activation_key or not stop_key:
        messagebox.showerror("Error", "Debes ingresar ambas teclas: activación y detener.")
        return

    start_autoclicking(cps, f"'{activation_key}'", f"'{stop_key}'", selected_button)
    messagebox.showinfo("Autoclicker Iniciado", "Pulsa la tecla o botón seleccionado para comenzar.")

root = tk.Tk()
root.title("Autoclicker Personalizado")
root.geometry("400x300")

tk.Label(root, text="Clics por segundo:").pack(pady=5)
entry_cps = tk.Entry(root)
entry_cps.insert(0, "10")
entry_cps.pack(pady=5)

tk.Label(root, text="Tecla o letra para activar:").pack(pady=5)
entry_key = tk.Entry(root)
entry_key.insert(0, "f")
entry_key.pack(pady=5)

tk.Label(root, text="Tecla para detener:").pack(pady=5)
entry_stop = tk.Entry(root)
entry_stop.insert(0, "esc")
entry_stop.pack(pady=5)

tk.Label(root, text="Botón del mouse:").pack(pady=5)
button_var = tk.StringVar(value='Left Button')
tk.OptionMenu(root, button_var, *mouse_buttons.keys()).pack(pady=5)

tk.Button(root, text="Iniciar Autoclicker", command=validate_and_start).pack(pady=15)

root.mainloop()
