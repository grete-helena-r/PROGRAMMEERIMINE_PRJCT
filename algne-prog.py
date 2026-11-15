import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style

working = 25 * 60
s_breaktime = 5 * 60
l_breaktime = 15 * 60

class PomodoroTimer:

    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("250x300")
        self.root.title("Beginning")

        self.style = Style(theme="simplex")

        self.timer_label = tk.Label(self.root,font=("TkDefaultFont", 40),text="25:00")
        self.timer_label.pack(pady=20)

        self.start_button = ttk.Button(
            self.root,
            text="Alusta",
            command=self.start_timer)
        
        self.start_button.pack(pady=5)

        self.stop_button = ttk.Button(self.root,text="Lõpeta",command=self.stop_timer,state=tk.DISABLED)
        
        self.stop_button.pack(pady=5)

        self.worktime = working
        self.breaktime = s_breaktime

        self.is_worktime = True
        self.pomodoros_completed = 0
        self.is_running = False

        self.root.mainloop()

    def start_timer(self):
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.is_running = True
        self.update_timer()

    def stop_timer(self):
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.is_running = False

    def update_timer(self):
        if self.is_running:
            if self.is_worktime:
                self.worktime -= 1

                if self.worktime <= 0:
                    self.is_worktime = False
                    self.pomodoros_completed += 1

                    self.breaktime = (l_breaktime
                        if self.pomodoros_completed % 4 == 0
                        else s_breaktime)

                    messagebox.showinfo("Tubli!"
                        if self.pomodoros_completed % 4 == 0
                        else "Hea töö!",
                        "Tee pikem paus, puhka hetkeks silmi ja aju."
                        if self.pomodoros_completed % 4 == 0
                        else "Tee väike hingepaus :)")

            else:
                self.breaktime -= 1
                if self.breaktime <= 0:
                    self.is_worktime = True
                    self.worktime = working

                    messagebox.showinfo("Tööaeg!", "Aeg naasta!")

            current_time = (self.worktime
                if self.is_worktime
                else self.breaktime)

            minutes, seconds = divmod(current_time, 60)

            self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")

            self.root.after(1000, self.update_timer)


PomodoroTimer()