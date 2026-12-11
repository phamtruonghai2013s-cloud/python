import tkinter as tk
import random
import math

root = tk.Tk()
root.title("BAO - CYBER SYSTEM")
root.attributes("-fullscreen", True)
root.configure(bg="#03030c")

W = root.winfo_screenwidth()
H = root.winfo_screenheight()

canvas = tk.Canvas(root, bg="#03030c", highlightthickness=0)
canvas.pack(fill="both", expand=True)

root.bind("<Escape>", lambda e: root.destroy())

# Hacker grid
for x in range(0, W, 45):
    canvas.create_line(x, 0, x, H, fill="#10102a")

for y in range(0, H, 45):
    canvas.create_line(0, y, W, y, fill="#10102a")

# Digital particles
particles = []

for i in range(120):
    x = random.randint(0, W)
    y = random.randint(0, H)
    speed = random.uniform(0.5, 2.5)

    item = canvas.create_text(
        x, y,
        text=random.choice("01<>/{}[]"),
        fill="#164e79",
        font=("Consolas", random.randint(9, 16))
    )

    particles.append([item, x, y, speed])

# Main title
font_size = max(45, min(100, W // 15))
font = ("Bahnschrift", font_size, "bold")

title = "trường hải"

# Shadow
shadow = canvas.create_text(
    W/2+6, H/2+6,
    text="",
    font=font,
    fill="#17002d"
)

# Neon glow layers
glow1 = canvas.create_text(
    W/2, H/2,
    text="",
    font=font,
    fill="#0044aa"
)

glow2 = canvas.create_text(
    W/2, H/2,
    text="",
    font=font,
    fill="#0066ff"
)

# Main text
main = canvas.create_text(
    W/2, H/2,
    text="",
    font=font,
    fill="#ffffff"
)

# Laser
laser = canvas.create_line(
    0, H/2+75, 0, H/2+75,
    fill="#00ffff",
    width=3
)

# Glitch bars
bars = []

for i in range(10):
    bar = canvas.create_rectangle(
        -100, 0, -50, 4,
        fill=random.choice(["#00ffff", "#8a2bff"]),
        outline=""
    )
    bars.append(bar)

# Small digital labels
label1 = canvas.create_text(
    35, 35,
    anchor="nw",
    text="[ SYSTEM ONLINE ]",
    font=("Consolas", 12, "bold"),
    fill="#00d9ff"
)

label2 = canvas.create_text(
    35, 60,
    anchor="nw",
    text="ACCESS GRANTED // 2026",
    font=("Consolas", 10),
    fill="#465c91"
)

# Animation
t = 0
revealed = 0
complete = False

def animate():
    global t, revealed, complete
    t += 1

    # Moving digital particles
    for p in particles:
        item, x, y, speed = p

        y += speed

        if y > H:
            y = -10
            x = random.randint(0, W)

        p[1], p[2] = x, y
        canvas.coords(item, x, y)

        if random.random() < 0.025:
            canvas.itemconfig(
                item,
                fill=random.choice([
                    "#00ffff", "#164e79", "#773cff"
                ])
            )

    # Decode text
    if t % 7 == 0 and not complete:
        revealed += 1

        if revealed >= len(title):
            revealed = len(title)
            complete = True

    current = title[:revealed]

    # Glitch displacement
    offset = random.randint(-5, 5) if (
        complete and t % 9 < 2
    ) else 0

    # Vertical vibration
    wave = math.sin(t * 0.04) * 2 if complete else 0

    for item, dx, dy in [
        (shadow, 6, 6),
        (glow1, 0, 0),
        (glow2, 0, 0),
        (main, 0, 0)
    ]:
        canvas.itemconfig(item, text=current)
        canvas.coords(
            item,
            W/2 + dx + offset,
            H/2 + dy + wave
        )

    # Neon colors
    pulse = int(170 + 85 * math.sin(t * 0.06))
    cyan = f"#00{pulse:02x}ff"

    canvas.itemconfig(glow1, fill="#003b88")
    canvas.itemconfig(glow2, fill=cyan)
    canvas.itemconfig(main, fill="#e7fcff")

    # Laser scan
    laser_x = (t * 16) % (W + 300) - 150

    canvas.coords(
        laser,
        laser_x, H/2+78,
        laser_x+140, H/2+78
    )

    canvas.itemconfig(
        laser,
        fill="#00ffff"
    )

    # Random glitch bars
    for bar in bars:
        if random.random() < 0.06:
            x = random.randint(0, W)
            y = random.randint(0, H)

            canvas.coords(
                bar, x, y,
                x+random.randint(40, 200), y+3
            )
            canvas.itemconfig(bar, state="normal")
        else:
            canvas.itemconfig(bar, state="hidden")

    root.after(25, animate)

animate()
root.mainloop()