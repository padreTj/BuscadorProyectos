import os
import sys
import time
import threading
import tkinter as tk
import customtkinter as ctk
import json
from tkinterdnd2 import TkinterDnD, DND_FILES, COPY

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# sys.frozen es True cuando corre como .exe compilado con PyInstaller
if getattr(sys, 'frozen', False):
    _DIR = os.path.dirname(sys.executable)
else:
    _DIR = os.path.dirname(os.path.abspath(__file__))

class BuscadorPro(ctk.CTk):
    def __init__(self):
        super().__init__()
        TkinterDnD._require(self)  # Inyecta soporte DnD en la ventana CTk

        self.title("Buscador de proyectos - Luis Enrique Alvarez de la Rocha")
        self.geometry("1000x800")

        self.config_file = os.path.join(_DIR, "config.json")
        self.ruta_raiz = self.cargar_config()
        self.archivos_indexados = []
        self.filtro_extension = "PDF"
        self._filter_job = None
        self._btns_filtro = {}
        self._last_scan = 0

        # --- UI ---
        self.frame_top = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_top.pack(pady=10, padx=20, fill="x")

        self.btn_config = ctk.CTkButton(self.frame_top, text="⚙️ Configurar",
                                        command=self.cambiar_ruta, width=100)
        self.btn_config.pack(side="right")

        self.lbl_ruta = ctk.CTkLabel(self.frame_top, text=f"Carpeta: {self.ruta_raiz}", font=("Arial", 11))
        self.lbl_ruta.pack(side="left")

        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.filtrar)
        self.entry = ctk.CTkEntry(self, textvariable=self.entry_var,
                                  placeholder_text="🔍 Buscar proyecto...",
                                  height=45, width=800)
        self.entry.pack(pady=10, padx=20)

        # Filtros con feedback visual del activo
        self.frame_filtros = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_filtros.pack(pady=5, padx=20, fill="x")

        for opt in ["TODOS", "DWG", "PDF", "OUT", "CARPETAS"]:
            btn = ctk.CTkButton(self.frame_filtros, text=opt, width=70, height=26,
                                fg_color="#1f538d" if opt == "PDF" else "#333",
                                command=lambda o=opt: self.set_filtro(o))
            btn.pack(side="left", padx=5)
            self._btns_filtro[opt] = btn

        self.scroll_results = ctk.CTkScrollableFrame(self, label_text="Archivos recientes")
        self.scroll_results.pack(pady=10, padx=20, fill="both", expand=True)

        # Auto-refresh al ganar foco
        self.bind("<FocusIn>", self._on_focus)

        self.after(100, self.indexar_archivos)

    def _on_focus(self, event):
        if event.widget != self:
            return
        if time.time() - self._last_scan > 3:  # Cooldown de 3s para no re-escanear en cada clic
            self.indexar_archivos()

    def set_filtro(self, ext):
        self.filtro_extension = ext
        for opt, btn in self._btns_filtro.items():
            btn.configure(fg_color="#1f538d" if opt == ext else "#333")
        self._filtrar_ejecutar()

    def cargar_config(self):
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, "r") as f:
                    return json.load(f).get("ruta", os.getcwd())
        except: pass
        return os.getcwd()

    def cambiar_ruta(self):
        nueva = ctk.filedialog.askdirectory()
        if nueva:
            self.ruta_raiz = nueva
            self.lbl_ruta.configure(text=f"Carpeta: {nueva}")
            with open(self.config_file, "w") as f:
                json.dump({"ruta": nueva}, f)
            self.indexar_archivos()

    def indexar_archivos(self):
        self._last_scan = time.time()
        self.scroll_results.configure(label_text="Escaneando...")
        threading.Thread(target=self._escanear, daemon=True).start()

    def _escanear(self):
        resultado = []
        ext_validas = ('.dwg', '.dxf', '.pdf', '.f3d', '.out', '.png', '.jpg')

        if not os.path.exists(self.ruta_raiz):
            self.after(0, lambda: self.scroll_results.configure(label_text="Ruta no encontrada"))
            return

        for root, dirs, files in os.walk(self.ruta_raiz):
            for d in dirs:
                ruta_full = os.path.join(root, d)
                resultado.append({
                    "nombre": d, "ruta": ruta_full, "tipo": "📂",
                    "mtime": os.path.getmtime(ruta_full), "ext": "CARPETAS"
                })
            for f in files:
                ext_raw = os.path.splitext(f)[1].lower()
                if ext_raw in ext_validas:
                    ruta_full = os.path.join(root, f)
                    resultado.append({
                        "nombre": f, "ruta": ruta_full, "tipo": "📄",
                        "mtime": os.path.getmtime(ruta_full), "ext": ext_raw.replace(".", "").upper()
                    })

        resultado.sort(key=lambda x: x["mtime"], reverse=True)
        self.after(0, lambda: self._escaneo_completo(resultado))

    def _escaneo_completo(self, resultado):
        self.archivos_indexados = resultado
        self.scroll_results.configure(label_text="Archivos recientes")
        self._filtrar_ejecutar()

    def filtrar(self, *_):
        if self._filter_job:
            self.after_cancel(self._filter_job)
        self._filter_job = self.after(180, self._filtrar_ejecutar)

    def _filtrar_ejecutar(self):
        self._filter_job = None
        termino = self.entry_var.get().lower()

        coincidencias = [
            i for i in self.archivos_indexados
            if (termino in i["ruta"].lower()) and
               (self.filtro_extension == "TODOS" or self.filtro_extension == i["ext"])
        ][:50]

        widgets_existentes = self.scroll_results.winfo_children()

        for idx, item in enumerate(coincidencias):
            color_btn = "#1f538d" if item['tipo'] == "📄" else "#333"
            ruta_rel = os.path.relpath(item['ruta'], self.ruta_raiz)
            texto = f"{item['tipo']} {item['nombre']}\n{ruta_rel}"
            ruta_full = item["ruta"]

            if idx < len(widgets_existentes):
                fila = widgets_existentes[idx]
                hijos = fila.winfo_children()
                # hijos[0]=drag handle, hijos[1]=btn_main, hijos[2]=btn_carpeta
                hijos[0].dnd_bind('<<DragInitCmd>>',
                                  lambda _, r=ruta_full: (COPY, DND_FILES, "{" + r + "}"))
                hijos[1].configure(text=texto, fg_color=color_btn,
                                   command=lambda r=ruta_full: os.startfile(r))
                hijos[2].configure(command=lambda r=ruta_full: os.startfile(
                    r if os.path.isdir(r) else os.path.dirname(r)))
                fila.pack(fill="x", pady=2)
            else:
                f_item = ctk.CTkFrame(self.scroll_results, fg_color="transparent")
                f_item.pack(fill="x", pady=2)

                # tk.Label como drag handle — recibe eventos de mouse directamente
                drag_handle = tk.Label(f_item, text="⠿", cursor="fleur",
                                       bg="#2b2b2b", fg="#666", font=("Arial", 16), width=2)
                drag_handle.pack(side="left", padx=(2, 4), fill="y")
                drag_handle.drag_source_register(DND_FILES)
                drag_handle.dnd_bind('<<DragInitCmd>>',
                                     lambda _, r=ruta_full: (COPY, DND_FILES, "{" + r + "}"))

                ctk.CTkButton(f_item, text=texto, anchor="w", height=50,
                              fg_color=color_btn,
                              command=lambda r=ruta_full: os.startfile(r)
                              ).pack(side="left", fill="x", expand=True, padx=(0, 5))

                ctk.CTkButton(f_item, text="📂", width=40, height=50, fg_color="#444",
                              command=lambda r=ruta_full: os.startfile(
                                  r if os.path.isdir(r) else os.path.dirname(r))
                              ).pack(side="right")

        for idx in range(len(coincidencias), len(widgets_existentes)):
            widgets_existentes[idx].pack_forget()

if __name__ == "__main__":
    app = BuscadorPro()
    app.mainloop()
