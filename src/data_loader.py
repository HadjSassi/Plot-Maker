"""
Module de chargement et gestion des données (CSV, Excel).
"""
import pandas as pd
import numpy as np
from tkinter import filedialog, messagebox


def load_file(parent=None) -> pd.DataFrame | None:
    """Ouvre une boîte de dialogue pour charger un fichier CSV ou Excel."""
    filepath = filedialog.askopenfilename(
        title="Ouvrir un fichier de données",
        filetypes=[
            ("Fichiers CSV", "*.csv"),
            ("Fichiers Excel", "*.xlsx *.xls"),
            ("Tous les fichiers", "*.*"),
        ],
    )
    if not filepath:
        return None
    try:
        if filepath.endswith((".xlsx", ".xls")):
            df = pd.read_excel(filepath)
        else:
            df = pd.read_csv(filepath)
        return df
    except Exception as e:
        messagebox.showerror("Erreur de chargement", str(e))
        return None


def generate_sample_data(kind: str = "linear") -> pd.DataFrame:
    """Génère des données d'exemple selon le type demandé."""
    np.random.seed(42)
    x = np.linspace(0, 10, 100)
    if kind == "linear":
        y1 = 2 * x + np.random.normal(0, 0.5, 100)
        y2 = -x + 10 + np.random.normal(0, 0.5, 100)
        return pd.DataFrame({"X": x, "Y1 (Linéaire)": y1, "Y2 (Linéaire)": y2})
    elif kind == "sine":
        y1 = np.sin(x) + np.random.normal(0, 0.1, 100)
        y2 = np.cos(x) + np.random.normal(0, 0.1, 100)
        return pd.DataFrame({"X": x, "Sin(X)": y1, "Cos(X)": y2})
    elif kind == "gaussian":
        y = np.random.normal(5, 1.5, 200)
        return pd.DataFrame({"Valeurs": y})
    elif kind == "categories":
        cats = ["A", "B", "C", "D", "E"]
        vals = [23, 45, 12, 67, 34]
        errs = [2, 4, 1, 5, 3]
        return pd.DataFrame({"Catégorie": cats, "Valeur": vals, "Erreur": errs})
    elif kind == "scatter":
        x = np.random.normal(5, 2, 150)
        y = 1.5 * x + np.random.normal(0, 1, 150)
        color = np.random.uniform(0, 1, 150)
        return pd.DataFrame({"X": x, "Y": y, "Couleur": color})
    elif kind == "box":
        data = {
            "Groupe A": np.random.normal(10, 2, 50),
            "Groupe B": np.random.normal(12, 3, 50),
            "Groupe C": np.random.normal(8, 1.5, 50),
            "Groupe D": np.random.normal(15, 4, 50),
        }
        return pd.DataFrame(data)
    elif kind == "heatmap":
        cols = [f"Col {i}" for i in range(1, 9)]
        rows = [f"Ligne {i}" for i in range(1, 9)]
        data = np.random.rand(8, 8)
        return pd.DataFrame(data, index=rows, columns=cols)
    return pd.DataFrame()

