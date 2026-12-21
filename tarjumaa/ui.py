"""Small Tkinter interface for Tarjumaa Mujahid."""
import tkinter as tk
from tkinter import messagebox, ttk

from .engine import ModelNotInstalledError, TranslationEngine

APP_NAME = "Tarjumaa Mujahid"
LANGUAGES = ("Somali", "English", "Arabic")


class TarjumaaApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.engine = TranslationEngine()
        root.title(APP_NAME)
        root.geometry("900x620")
        root.minsize(720, 500)
        root.configure(bg="#101a17")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TLabel", background="#101a17", foreground="#eef5f1")
        style.configure("TButton", padding=8)
        style.configure("TCombobox", padding=5)

        header = tk.Frame(root, bg="#173d30", padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(header, text=APP_NAME, bg="#173d30", fg="#ffffff",
                 font=("Segoe UI", 21, "bold")).pack(anchor="w")
        tk.Label(header, text="Tarjumaad ku shaqaysa qalabkaaga",
                 bg="#173d30", fg="#c8e3d6",
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(4, 0))

        controls = tk.Frame(root, bg="#101a17", padx=22, pady=16)
        controls.pack(fill="x")
        self.source = tk.StringVar(value="Somali")
        self.target = tk.StringVar(value="English")
        ttk.Label(controls, text="Laga turjumayo").pack(side="left")
        ttk.Combobox(controls, textvariable=self.source, values=LANGUAGES,
                     state="readonly", width=14).pack(side="left", padx=(8, 18))
        ttk.Button(controls, text="Is-weydaari", command=self.swap).pack(side="left")
        ttk.Label(controls, text="Loogu turjumayo").pack(side="left", padx=(18, 0))
        ttk.Combobox(controls, textvariable=self.target, values=LANGUAGES,
                     state="readonly", width=14).pack(side="left", padx=8)

        body = tk.Frame(root, bg="#101a17", padx=22)
        body.pack(fill="both", expand=True)
        left = tk.Frame(body, bg="#1a2923")
        right = tk.Frame(body, bg="#1a2923")
        left.pack(side="left", fill="both", expand=True, padx=(0, 7))
        right.pack(side="left", fill="both", expand=True, padx=(7, 0))
        tk.Label(left, text="Qoraalkaaga", bg="#1a2923", fg="#dcebe3",
                 font=("Segoe UI", 10, "bold"), padx=12, pady=10).pack(anchor="w")
        tk.Label(right, text="Tarjumaadda", bg="#1a2923", fg="#dcebe3",
                 font=("Segoe UI", 10, "bold"), padx=12, pady=10).pack(anchor="w")
        self.input_text = tk.Text(left, wrap="word", font=("Segoe UI", 12),
                                  bg="#f7faf8", fg="#17221d", relief="flat",
                                  padx=12, pady=12, undo=True)
        self.output_text = tk.Text(right, wrap="word", font=("Segoe UI", 12),
                                   bg="#eaf1ed", fg="#17221d", relief="flat",
                                   padx=12, pady=12, state="disabled")
        self.input_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.output_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        footer = tk.Frame(root, bg="#101a17", padx=22, pady=14)
        footer.pack(fill="x")
        ttk.Button(footer, text="Turjun", command=self.translate).pack(side="left")
        ttk.Button(footer, text="Nadiifi", command=self.clear).pack(side="left", padx=8)
        self.status = tk.StringVar(
            value="Nooca aasaasiga ah. Model-ka offline weli waa la diyaarinayaa."
        )
        ttk.Label(footer, textvariable=self.status).pack(side="left", padx=12)

    def swap(self):
        a, b = self.source.get(), self.target.get()
        self.source.set(b)
        self.target.set(a)
        old = self.input_text.get("1.0", "end-1c")
        out = self.output_text.get("1.0", "end-1c")
        self.input_text.delete("1.0", "end")
        self.input_text.insert("1.0", out)
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", old)
        self.output_text.configure(state="disabled")

    def translate(self):
        text = self.input_text.get("1.0", "end-1c")
        try:
            result = self.engine.translate(text, self.source.get(), self.target.get())
        except ModelNotInstalledError as exc:
            messagebox.showinfo(APP_NAME, str(exc))
            self.status.set("Model-ka tarjumaadda wali lama darin.")
            return
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result)
        self.output_text.configure(state="disabled")

    def clear(self):
        self.input_text.delete("1.0", "end")
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.configure(state="disabled")


def main():
    root = tk.Tk()
    TarjumaaApp(root)
    root.mainloop()
