
import tkinter as tk
from tkinter import ttk

class ConveyorSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Industrial Conveyor Control")
        self.root.geometry("600x500")
        self.running = False
        self.speed = 0

        tk.Label(
            root,
            text="INDUSTRIAL CONVEYOR SYSTEM",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        self.status = tk.Label(
            root, text="PAUSED",
            font=("Arial", 14, "bold"),
            fg="red"
        )
        self.status.pack(pady=10)

        tk.Label(root, text="Conveyor Speed").pack()

        self.speed_slider = tk.Scale(
            root, from_=0, to=100,
            orient="horizontal",
            length=350,
            command=self.update_speed
        )
        self.speed_slider.pack(pady=10)

        self.speed_label = tk.Label(
            root, text="Speed: 0%",
            font=("Arial", 14)
        )
        self.speed_label.pack()

        self.led = tk.Label(
            root, text="RGB LED: OFF",
            font=("Arial", 13)
        )
        self.led.pack(pady=10)

        tk.Button(
            root, text="START / PAUSE",
            command=self.toggle,
            bg="lightblue"
        ).pack(pady=10)

        tk.Button(
            root, text="ACTIVATE DIVERTER",
            command=self.diverter,
            bg="orange"
        ).pack(pady=10)

        self.gate = tk.Label(
            root, text="Diverter: INACTIVE",
            font=("Arial", 13)
        )
        self.gate.pack(pady=10)

        self.warning = tk.Label(
            root, text="System Normal",
            font=("Arial", 12)
        )
        self.warning.pack(pady=10)

    def toggle(self):
        self.running = not self.running

        if self.running:
            self.status.config(text="RUNNING", fg="green")
        else:
            self.status.config(text="PAUSED", fg="red")

    def update_speed(self, value):
        self.speed = int(value)

        if not self.running:
            self.speed_label.config(text="Speed: 0% (Paused)")
            self.led.config(text="RGB LED: OFF")
            return

        self.speed_label.config(
            text=f"Speed: {self.speed}%"
        )

        if self.speed <= 40:
            color = "green"
            state = "SAFE"
        elif self.speed <= 80:
            color = "yellow"
            state = "MEDIUM"
        else:
            color = "red"
            state = "MAXIMUM"

        self.led.config(
            text=f"RGB LED: {state}",
            fg=color
        )

        if self.speed >= 100:
            self.warning.config(
                text="WARNING: MAXIMUM SPEED!",
                fg="red"
            )
        else:
            self.warning.config(
                text="System Normal",
                fg="green"
            )

    def diverter(self):
        self.gate.config(
            text="Diverter: ACTIVATED",
            fg="orange"
        )
        self.root.after(
            2000,
            lambda: self.gate.config(
                text="Diverter: INACTIVE",
                fg="black"
            )
        )


root = tk.Tk()
app = ConveyorSystem(root)
root.mainloop()
