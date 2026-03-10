"""
Fenêtre principale de l'application style Origin.
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from src.data_loader import load_file, generate_sample_data
from src.plot_engine import (
    plot_line, plot_scatter, plot_bar,
    plot_histogram, plot_box, plot_heatmap,
    plot_area, plot_surface_3d, plot_correlation,
)
from src.gui.plot_options import PlotOptionsPanel

PLOT_TYPES = [
    "Ligne",
    "Nuage de points",
    "Barres",
    "Histogramme",
    "Boîte à moustaches",
    "Carte thermique",
    "Aire",
    "Surface 3D",
    "Corrélation",
]

SAMPLE_DATASETS = {
    "Données linéaires": "linear",
    "Sinusoïdes": "sine",
    "Distribution gaussienne": "gaussian",
    "Catégories": "categories",
    "Nuage coloré": "scatter",
    "Groupes (boxplot)": "box",
    "Grille (heatmap)": "heatmap",
}


class DataTableWindow(tk.Toplevel):
    """Fenêtre de prévisualisation du tableau de données."""
    def __init__(self, parent, df: pd.DataFrame):
        super().__init__(parent)
        self.title("📋 Tableau de données")
        self.geometry("750x400")
        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=8, pady=8)
        cols = list(df.columns)
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=15)
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=max(80, len(str(col)) * 9), anchor="center")
        for _, row in df.head(200).iterrows():
            tree.insert("", "end", values=[f"{v:.4f}" if isinstance(v, float) else str(v)
                                           for v in row])
        vsb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")
        tree.pack(fill="both", expand=True)
        ttk.Label(self, text=f"  {len(df)} lignes × {len(df.columns)} colonnes",
                  foreground="gray").pack(anchor="w", padx=8, pady=2)


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("📊 HADJ SASSI Mahdi Plot Maker")
        self.geometry("1300x820")
        self.minsize(1000, 650)
        self._df: pd.DataFrame | None = None
        self._current_fig: Figure | None = None
        self._canvas: FigureCanvasTkAgg | None = None
        self._toolbar = None
        self._build_menu()
        self._build_ui()
        self._load_sample("linear")

    # ── Menu ────────────────────────────────────────────────────────────────

    def _build_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        # Fichier
        m_file = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Fichier", menu=m_file)
        m_file.add_command(label="📂 Ouvrir CSV/Excel…", command=self._open_file)
        m_file.add_separator()
        m_sample = tk.Menu(m_file, tearoff=0)
        for name, kind in SAMPLE_DATASETS.items():
            m_sample.add_command(label=name,
                                 command=lambda k=kind: self._load_sample(k))
        m_file.add_cascade(label="🔬 Données d'exemple", menu=m_sample)
        m_file.add_separator()
        m_file.add_command(label="💾 Exporter le graphique…", command=self._export)
        m_file.add_separator()
        m_file.add_command(label="Quitter", command=self.quit)

        # Affichage
        m_view = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Affichage", menu=m_view)
        m_view.add_command(label="📋 Voir le tableau de données", command=self._show_table)

        # Aide
        m_help = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Aide", menu=m_help)
        m_help.add_command(label="À propos", command=self._about)

    # ── UI principale ────────────────────────────────────────────────────────

    def _build_ui(self):
        # Barre d'outils rapide
        toolbar_frame = ttk.Frame(self, relief="flat")
        toolbar_frame.pack(fill="x", padx=4, pady=(4, 0))
        ttk.Button(toolbar_frame, text="📂 Ouvrir", width=10,
                   command=self._open_file).pack(side="left", padx=2)
        ttk.Button(toolbar_frame, text="💾 Exporter", width=10,
                   command=self._export).pack(side="left", padx=2)
        ttk.Button(toolbar_frame, text="📋 Tableau", width=10,
                   command=self._show_table).pack(side="left", padx=2)
        self._info_label = ttk.Label(toolbar_frame, text="", foreground="#555555")
        self._info_label.pack(side="right", padx=8)

        # Panneau principal (gauche + droite)
        paned = ttk.PanedWindow(self, orient="horizontal")
        paned.pack(fill="both", expand=True, padx=4, pady=4)

        # ── Panneau gauche (contrôles) ──
        left = ttk.Frame(paned, width=280)
        left.pack_propagate(False)
        paned.add(left, weight=0)
        self._build_left_panel(left)

        # ── Zone graphique (droite) ──
        right = ttk.Frame(paned)
        paned.add(right, weight=1)
        self._plot_frame = right

    def _build_left_panel(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True)

        # Tab 1 : Type de graphique & colonnes
        tab1 = ttk.Frame(nb, padding=8)
        nb.add(tab1, text="📈 Données")

        ttk.Label(tab1, text="Type de graphique :").pack(anchor="w")
        self.plot_type_var = tk.StringVar(value=PLOT_TYPES[0])
        cb = ttk.Combobox(tab1, textvariable=self.plot_type_var,
                          values=PLOT_TYPES, state="readonly")
        cb.pack(fill="x", pady=(0, 8))
        cb.bind("<<ComboboxSelected>>", lambda _: self._refresh_col_selectors())

        ttk.Label(tab1, text="Colonne X / Catégorie :").pack(anchor="w")
        self.x_col_var = tk.StringVar()
        self.x_col_cb = ttk.Combobox(tab1, textvariable=self.x_col_var, state="readonly")
        self.x_col_cb.pack(fill="x", pady=(0, 8))

        ttk.Label(tab1, text="Colonnes Y (Ctrl+clic pour multi) :").pack(anchor="w")
        self.y_listbox = tk.Listbox(tab1, selectmode="multiple", height=8,
                                    exportselection=False)
        self.y_listbox.pack(fill="x", pady=(0, 8))
        sb = ttk.Scrollbar(tab1, orient="vertical", command=self.y_listbox.yview)
        self.y_listbox.configure(yscrollcommand=sb.set)

        ttk.Label(tab1, text="Colonne couleur / erreur (optionnel) :").pack(anchor="w")
        self.extra_col_var = tk.StringVar()
        self.extra_col_cb = ttk.Combobox(tab1, textvariable=self.extra_col_var,
                                         state="readonly")
        self.extra_col_cb.pack(fill="x", pady=(0, 12))

        ttk.Button(tab1, text="▶  Tracer le graphique",
                   command=self._draw).pack(fill="x")

        # Tab 2 : Options graphique
        tab2 = ttk.Frame(nb, padding=4)
        nb.add(tab2, text="⚙ Options")
        scroll_frame = self._scrollable(tab2)
        self.options_panel = PlotOptionsPanel(scroll_frame, on_apply_callback=self._draw)
        self.options_panel.pack(fill="x", padx=4, pady=4)

    def _scrollable(self, parent) -> ttk.Frame:
        """Crée un frame scrollable."""
        canvas = tk.Canvas(parent, highlightthickness=0)
        vsb = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        inner = ttk.Frame(canvas)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.itemconfig(win_id, width=canvas.winfo_width())

        inner.bind("<Configure>", _on_configure)
        canvas.bind("<Configure>", _on_configure)
        inner.bind("<MouseWheel>", lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))
        return inner

    # ── Chargement des données ───────────────────────────────────────────────

    def _open_file(self):
        df = load_file(self)
        if df is not None:
            self._df = df
            self._refresh_col_selectors()
            self._info_label.config(
                text=f"  {len(df)} lignes × {len(df.columns)} colonnes — {', '.join(df.columns[:4])}…")

    def _load_sample(self, kind: str):
        self._df = generate_sample_data(kind)
        self._refresh_col_selectors()
        names = {v: k for k, v in SAMPLE_DATASETS.items()}
        self._info_label.config(
            text=f"  Données : {names.get(kind, kind)} — "
                 f"{len(self._df)} lignes × {len(self._df.columns)} colonnes")
        self._draw()

    def _refresh_col_selectors(self):
        if self._df is None:
            return
        cols = list(self._df.columns)
        num_cols = list(self._df.select_dtypes(include="number").columns)

        self.x_col_cb["values"] = cols
        if cols:
            self.x_col_var.set(cols[0])

        self.y_listbox.delete(0, "end")
        for c in num_cols:
            self.y_listbox.insert("end", c)
        if num_cols:
            self.y_listbox.selection_set(0)

        self.extra_col_cb["values"] = [""] + cols
        self.extra_col_var.set("")

    # ── Dessin ──────────────────────────────────────────────────────────────

    def _draw(self):
        if self._df is None:
            messagebox.showinfo("Aucune donnée", "Chargez d'abord un fichier de données.")
            return

        plot_type = self.plot_type_var.get()
        x_col = self.x_col_var.get()
        sel = self.y_listbox.curselection()
        y_cols = [self.y_listbox.get(i) for i in sel]
        extra = self.extra_col_var.get() or None
        opts = self.options_panel.get_opts()
        if opts.get("xlabel_override"):
            x_col_label = opts["xlabel_override"]
        else:
            x_col_label = x_col

        try:
            if plot_type == "Ligne":
                if not y_cols:
                    y_cols = [self._df.select_dtypes(include="number").columns[0]]
                fig = plot_line(self._df, x_col, y_cols, opts)
            elif plot_type == "Nuage de points":
                y = y_cols[0] if y_cols else self._df.select_dtypes(include="number").columns[0]
                fig = plot_scatter(self._df, x_col, y, opts, color_col=extra)
            elif plot_type == "Barres":
                if not y_cols:
                    y_cols = [self._df.select_dtypes(include="number").columns[0]]
                fig = plot_bar(self._df, x_col, y_cols, opts, err_col=extra)
            elif plot_type == "Histogramme":
                col = y_cols[0] if y_cols else self._df.select_dtypes(include="number").columns[0]
                fig = plot_histogram(self._df, col, opts)
            elif plot_type == "Boîte à moustaches":
                if not y_cols:
                    y_cols = list(self._df.select_dtypes(include="number").columns)
                fig = plot_box(self._df, y_cols, opts)
            elif plot_type == "Carte thermique":
                fig = plot_heatmap(self._df, opts)
            elif plot_type == "Aire":
                if not y_cols:
                    y_cols = list(self._df.select_dtypes(include="number").columns[:2])
                fig = plot_area(self._df, x_col, y_cols, opts)
            elif plot_type == "Surface 3D":
                fig = plot_surface_3d(self._df, opts)
            elif plot_type == "Corrélation":
                fig = plot_correlation(self._df, opts)
            else:
                return
        except Exception as e:
            messagebox.showerror("Erreur de tracé", str(e))
            return

        self._render_figure(fig)
        self.options_panel.set_title_hint(opts.get("title", "Mon graphique"))

    def _render_figure(self, fig: Figure):
        """Affiche la figure matplotlib dans la zone graphique."""
        # Nettoyer l'ancien canvas
        for widget in self._plot_frame.winfo_children():
            widget.destroy()

        self._current_fig = fig
        self._canvas = FigureCanvasTkAgg(fig, master=self._plot_frame)
        self._canvas.draw()

        self._toolbar = NavigationToolbar2Tk(self._canvas, self._plot_frame)
        self._toolbar.update()

        self._canvas.get_tk_widget().pack(fill="both", expand=True)

    # ── Export ──────────────────────────────────────────────────────────────

    def _export(self):
        if self._current_fig is None:
            messagebox.showinfo("Rien à exporter", "Tracez d'abord un graphique.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"), ("SVG", "*.svg"),
                ("PDF", "*.pdf"), ("TIFF", "*.tiff"),
            ],
            title="Exporter le graphique",
        )
        if path:
            dpi = 150 if path.endswith((".svg", ".pdf")) else 300
            self._current_fig.savefig(path, dpi=dpi, bbox_inches="tight")
            messagebox.showinfo("Export réussi", f"Graphique enregistré :\n{path}")

    # ── Tableau ─────────────────────────────────────────────────────────────

    def _show_table(self):
        if self._df is None:
            messagebox.showinfo("Aucune donnée", "Chargez d'abord un fichier de données.")
            return
        DataTableWindow(self, self._df)

    # ── À propos ────────────────────────────────────────────────────────────

    def _about(self):
        messagebox.showinfo(
            "À propos — HADJ SASSI Mahdi Plot Maker",
            "HADJ SASSI Mahdi Plot Maker v1.0\n\n"
            "Application de visualisation scientifique\n"
            "inspirée de OriginLab.\n\n"
            "Bibliothèques : matplotlib, pandas,\n"
            "numpy, scipy, seaborn.",
        )

