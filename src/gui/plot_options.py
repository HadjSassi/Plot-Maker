"""
Panneau de personnalisation des graphiques (titre, axes, style).
"""
import tkinter as tk
from tkinter import ttk, colorchooser


class PlotOptionsPanel(ttk.LabelFrame):
    """Widget de panneau d'options pour personnaliser les graphiques."""

    def __init__(self, parent, on_apply_callback, **kwargs):
        super().__init__(parent, text="⚙ Options du graphique", padding=8, **kwargs)
        self._callback = on_apply_callback
        self._build()

    def _build(self):
        row = 0

        # ── Titre ──────────────────────────────────────────────────────────
        ttk.Label(self, text="Titre :").grid(row=row, column=0, sticky="w", pady=2)
        self.title_var = tk.StringVar(value="Mon graphique")
        ttk.Entry(self, textvariable=self.title_var, width=28).grid(
            row=row, column=1, columnspan=2, sticky="ew", pady=2)
        row += 1

        # ── Label X ────────────────────────────────────────────────────────
        ttk.Label(self, text="Label X :").grid(row=row, column=0, sticky="w", pady=2)
        self.xlabel_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.xlabel_var, width=28).grid(
            row=row, column=1, columnspan=2, sticky="ew", pady=2)
        row += 1

        # ── Label Y ────────────────────────────────────────────────────────
        ttk.Label(self, text="Label Y :").grid(row=row, column=0, sticky="w", pady=2)
        self.ylabel_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.ylabel_var, width=28).grid(
            row=row, column=1, columnspan=2, sticky="ew", pady=2)
        row += 1

        # ── Limites axes ───────────────────────────────────────────────────
        ttk.Separator(self, orient="horizontal").grid(
            row=row, column=0, columnspan=3, sticky="ew", pady=4)
        row += 1

        ttk.Label(self, text="X min / max :").grid(row=row, column=0, sticky="w", pady=2)
        self.xmin_var = tk.StringVar()
        self.xmax_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.xmin_var, width=8).grid(
            row=row, column=1, sticky="ew", padx=(0, 2))
        ttk.Entry(self, textvariable=self.xmax_var, width=8).grid(
            row=row, column=2, sticky="ew")
        row += 1

        ttk.Label(self, text="Y min / max :").grid(row=row, column=0, sticky="w", pady=2)
        self.ymin_var = tk.StringVar()
        self.ymax_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.ymin_var, width=8).grid(
            row=row, column=1, sticky="ew", padx=(0, 2))
        ttk.Entry(self, textvariable=self.ymax_var, width=8).grid(
            row=row, column=2, sticky="ew")
        row += 1

        # ── Style ──────────────────────────────────────────────────────────
        ttk.Separator(self, orient="horizontal").grid(
            row=row, column=0, columnspan=3, sticky="ew", pady=4)
        row += 1

        ttk.Label(self, text="Épaisseur ligne :").grid(row=row, column=0, sticky="w")
        self.lw_var = tk.DoubleVar(value=1.8)
        ttk.Spinbox(self, from_=0.5, to=5.0, increment=0.5,
                    textvariable=self.lw_var, width=6).grid(
            row=row, column=1, columnspan=2, sticky="w")
        row += 1

        ttk.Label(self, text="Taille marqueur :").grid(row=row, column=0, sticky="w")
        self.ms_var = tk.IntVar(value=5)
        ttk.Spinbox(self, from_=2, to=15, increment=1,
                    textvariable=self.ms_var, width=6).grid(
            row=row, column=1, columnspan=2, sticky="w")
        row += 1

        ttk.Label(self, text="Taille police :").grid(row=row, column=0, sticky="w")
        self.fs_var = tk.IntVar(value=12)
        ttk.Spinbox(self, from_=8, to=24, increment=1,
                    textvariable=self.fs_var, width=6).grid(
            row=row, column=1, columnspan=2, sticky="w")
        row += 1

        # ── Checkboxes ─────────────────────────────────────────────────────
        ttk.Separator(self, orient="horizontal").grid(
            row=row, column=0, columnspan=3, sticky="ew", pady=4)
        row += 1

        self.legend_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(self, text="Afficher la légende",
                        variable=self.legend_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        self.fit_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(self, text="Ajouter régression linéaire",
                        variable=self.fit_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        self.kde_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(self, text="Courbe KDE (histogramme)",
                        variable=self.kde_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        self.normal_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(self, text="Courbe normale (histogramme)",
                        variable=self.normal_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        self.points_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(self, text="Afficher les points (boxplot)",
                        variable=self.points_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        self.annot_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(self, text="Annoter la heatmap",
                        variable=self.annot_var).grid(
            row=row, column=0, columnspan=3, sticky="w")
        row += 1

        # ── Bouton Appliquer ───────────────────────────────────────────────
        ttk.Button(self, text="▶  Appliquer",
                   command=self._callback).grid(
            row=row, column=0, columnspan=3, sticky="ew", pady=(10, 2))

        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)

    def get_opts(self) -> dict:
        """Retourne les options saisies sous forme de dictionnaire."""
        def safe_float(v):
            try:
                return float(v) if v.strip() else None
            except Exception:
                return None

        return {
            "title": self.title_var.get(),
            "ylabel": self.ylabel_var.get() or "Valeurs",
            "xlabel_override": self.xlabel_var.get() or None,
            "xmin": safe_float(self.xmin_var.get()),
            "xmax": safe_float(self.xmax_var.get()),
            "ymin": safe_float(self.ymin_var.get()),
            "ymax": safe_float(self.ymax_var.get()),
            "line_width": self.lw_var.get(),
            "marker_size": self.ms_var.get(),
            "label_size": self.fs_var.get(),
            "title_size": self.fs_var.get() + 2,
            "legend": self.legend_var.get(),
            "show_fit": self.fit_var.get(),
            "show_kde": self.kde_var.get(),
            "show_normal": self.normal_var.get(),
            "show_points": self.points_var.get(),
            "annotate": self.annot_var.get(),
        }

    def set_title_hint(self, title: str):
        self.title_var.set(title)

