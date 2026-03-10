"""
Script de test non-GUI : génère tous les types de graphiques en PNG dans data/
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import matplotlib
matplotlib.use("Agg")  # backend sans affichage pour les tests

from src.data_loader import generate_sample_data
from src import plot_engine as pe

os.makedirs("data/test_output", exist_ok=True)

tests = [
    ("line",       lambda: pe.plot_line(generate_sample_data("linear"), "X",
                                        ["Y1 (Linéaire)", "Y2 (Linéaire)"],
                                        {"title": "Graphique en ligne", "show_fit": True})),
    ("scatter",    lambda: pe.plot_scatter(generate_sample_data("scatter"), "X", "Y",
                                           {"title": "Nuage de points"}, color_col="Couleur")),
    ("bar",        lambda: pe.plot_bar(generate_sample_data("categories"), "Catégorie",
                                       ["Valeur"], {"title": "Barres"}, err_col="Erreur")),
    ("histogram",  lambda: pe.plot_histogram(generate_sample_data("gaussian"), "Valeurs",
                                             {"title": "Histogramme"})),
    ("box",        lambda: pe.plot_box(generate_sample_data("box"),
                                       ["Groupe A", "Groupe B", "Groupe C", "Groupe D"],
                                       {"title": "Boxplot"})),
    ("heatmap",    lambda: pe.plot_heatmap(generate_sample_data("heatmap"),
                                           {"title": "Heatmap"})),
    ("area",       lambda: pe.plot_area(generate_sample_data("sine"), "X",
                                        ["Sin(X)", "Cos(X)"], {"title": "Aire"})),
    ("surface3d",  lambda: pe.plot_surface_3d(generate_sample_data("heatmap"),
                                              {"title": "Surface 3D"})),
    ("corr",       lambda: pe.plot_correlation(generate_sample_data("linear"),
                                               {"title": "Corrélation"})),
]

print("Génération des graphiques de test...")
for name, fn in tests:
    try:
        fig = fn()
        path = f"data/test_output/{name}.png"
        fig.savefig(path, dpi=120, bbox_inches="tight")
        print(f"  ✓  {name:12s} → {path}")
    except Exception as e:
        print(f"  ✗  {name:12s} → ERREUR: {e}")

print("\nTerminé.")

