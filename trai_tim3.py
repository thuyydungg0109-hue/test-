import math
import random
import tkinter as tk

W, H = 700, 650
CX, CY = W / 2, H / 2
MESSAGE = "Đóiiiiiiiiiiiiiiiiiiiiiiiiiii "   # đổi lời nhắn ở đây

def inside(x, y, z):
    a = x*x + 2.25*y*y + z*z - 1
    return a**3 - x*x * z**3 - 0.1125 * y*y * z**3 <= 0

points = []
while len(points) < 2000:
    x, y, z = random.uniform(-1.2, 1.2), random.uniform(-0.7, 0.7), random.uniform(-1.1, 1.3)
    if inside(x, y, z) and not inside(x*1.08, y*1.08, z*1.08):
        points.append((x, y, z))

root = tk.Tk()
root.title("Trái tim vũ trụ - bấm chuột để nổ")
canvas = tk.Canvas(root, width=W, height=H, bg="#05010f", highlightthickness=0)
canvas.pack()

stars = [canvas.create_text(random.randrange(W), random.randrange(H), text="·",
                            fill="white", font=("Arial", random.randint(8, 20)))
         for _ in range(120)]
dots = [canvas.create_oval(0, 0, 0, 0, outline="") for _ in points]
starts = [(random.uniform(0, W), random.uniform(0, H)) for _ in points]
letters = [canvas.create_text(0, 0, text=ch) for ch in MESSAGE]

progress = 0.0   # 0 = rải rác, 1 = ghép thành tim

def explode(event):
    global progress, starts
    progress = 0.0
    starts = [(CX + random.gauss(0, 260), CY + random.gauss(0, 240)) for _ in points]

canvas.bind("<Button-1>", explode)

def draw(frame=0):
    global progress
    progress = min(1.0, progress + 0.015)
    ease = 1 - (1 - progress) ** 3

    c, s = math.cos(frame * 0.035), math.sin(frame * 0.035)
    beat = 1 + 0.07 * math.sin(frame * 0.2) ** 6

    for dot, (x, y, z), (sx, sy) in zip(dots, points, starts):
        depth = x*s + y*c
        tx = CX + (x*c - y*s) * 200 * beat
        ty = CY - z * 200 * beat
        px = sx + (tx - sx) * ease
        py = sy + (ty - sy) * ease
        r = 1.7 + depth * 0.8
        color = "#ffb3c6" if depth > 0.35 else "#ff2e63" if depth > -0.3 else "#8a1550"
        canvas.coords(dot, px - r, py - r, px + r, py + r)
        canvas.itemconfig(dot, fill=color)

    for i, letter in enumerate(letters):
        a = i * 2 * math.pi / len(letters) + frame * 0.025
        depth = math.sin(a)
        canvas.coords(letter, CX - math.cos(a) * 310, CY + 30 + depth * 70)
        canvas.itemconfig(letter, font=("Arial", int(15 + depth * 6), "bold"),
                          fill="#ffe66d" if depth > 0 else "#7a6a3a")
        if depth > 0:
            canvas.tag_raise(letter)          # chữ ở trước tim
        else:
            canvas.tag_lower(letter, dots[0])  # chữ ở sau tim

    for star in random.sample(stars, 8):
        canvas.itemconfig(star, fill=random.choice(["white", "#666688", "#9fd8ff"]))

    root.after(30, draw, frame + 1)

draw()
root.mainloop()