import tkinter as tk
import time
import random

# 🌈 Rainbow Ball Animation
root = tk.Tk()
root.title("🌈 Rainbow Ball Animation")

c = tk.Canvas(root, width=400, height=300, bg="black")
c.pack()

ball = c.create_oval(180, 130, 220, 170, fill="red")
dx, dy = 3, 2

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]

def move_ball():
    global dx, dy  # Para modificar as variáveis globais

    c.move(ball, dx, dy)
    x1, y1, x2, y2 = c.coords(ball)

    if x1 <= 0 or x2 >= 400:
        dx = -dx
        c.itemconfig(ball, fill=random.choice(colors))

    if y1 <= 0 or y2 >= 300:
        dy = -dy
        c.itemconfig(ball, fill=random.choice(colors))

    # Agenda a próxima chamada da função após 10ms
    root.after(10, move_ball)

# Inicia a animação
move_ball()

# Executa o loop principal do Tkinter
root.mainloop()