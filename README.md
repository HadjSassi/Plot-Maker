# 📊 HADJ SASSI Mahdi Plot Maker

Une application de visualisation scientifique style **OriginPro**, développée en Python avec une interface graphique Tkinter et des graphiques de haute qualité grâce à Matplotlib.

---

## 🖥️ Aperçu

HADJ SASSI Mahdi Plot Maker est un outil de tracé scientifique interactif permettant de charger des données, de les visualiser sous différentes formes et d'exporter les graphiques générés.

---

## ✨ Fonctionnalités

- 📈 **9 types de graphiques disponibles :**
  - Ligne
  - Nuage de points
  - Barres
  - Histogramme
  - Boîte à moustaches (Boxplot)
  - Carte thermique (Heatmap)
  - Aire
  - Surface 3D
  - Corrélation

- 📂 **Chargement de données** depuis des fichiers CSV ou Excel
- 🧪 **Jeux de données d'exemple** intégrés pour démarrer rapidement :
  - Données linéaires
  - Sinusoïdes
  - Distribution gaussienne
  - Catégories
  - Nuage coloré
  - Groupes (boxplot)
  - Grille (heatmap)
- 🔧 **Panneau d'options** pour personnaliser chaque graphique (couleurs, tailles, axes…)
- 📋 **Prévisualisation des données** sous forme de tableau
- 💾 **Export** des graphiques en image
- 🧭 **Barre d'outils de navigation** intégrée (zoom, panoramique, sauvegarde)

---

## 📁 Structure du projet

```
PythonProject/
├── main.py                  # Point d'entrée de l'application
├── requirements.txt         # Dépendances Python
├── README.md
├── src/
│   ├── __init__.py
│   ├── data_loader.py       # Chargement et génération de données
│   ├── plot_engine.py       # Moteur de génération des graphiques
│   └── gui/
│       ├── __init__.py
│       ├── main_window.py   # Fenêtre principale de l'application
│       └── plot_options.py  # Panneau d'options des graphiques
└── data/
    └── test_output/         # Graphiques de test exportés
```

---

## 🚀 Installation

### Prérequis

- Python 3.10+
- Un environnement virtuel (recommandé)

### Étapes

1. **Cloner le projet ou se placer dans le dossier :**
   ```bash
   cd /path/to/PythonProject
   ```

2. **Créer et activer un environnement virtuel :**
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux / macOS
   .venv\Scripts\activate           # Windows
   ```

3. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Lancement

```bash
python main.py
```

---

## 📦 Dépendances

| Bibliothèque  | Version minimale | Rôle                                 |
|---------------|------------------|--------------------------------------|
| matplotlib    | ≥ 3.7.0          | Génération des graphiques            |
| pandas        | ≥ 2.0.0          | Manipulation des données             |
| numpy         | ≥ 1.24.0         | Calculs numériques                   |
| scipy         | ≥ 1.10.0         | Statistiques et ajustements de courbe|
| seaborn       | ≥ 0.12.0         | Styles et graphiques avancés         |
| openpyxl      | ≥ 3.1.0          | Lecture de fichiers Excel            |
| Pillow        | ≥ 9.0.0          | Traitement d'images                  |

---

## 👤 Auteur

**HADJ SASSI Mahdi**  
Application de visualisation scientifique — 2026

