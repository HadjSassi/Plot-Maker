"""
HADJ SASSI Mahdi Plot Maker — Application de visualisation scientifique
Lancement : python main.py
"""
import sys
import os

# Ajout du dossier racine au path pour les imports relatifs
sys.path.insert(0, os.path.dirname(__file__))

from src.gui.main_window import MainWindow


def main():
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()

