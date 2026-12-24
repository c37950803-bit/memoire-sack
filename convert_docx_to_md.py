#!/usr/bin/env python3
"""
Ouvre une boîte de dialogue pour choisir un fichier .docx,
le convertit en Markdown et sauvegarde le résultat au même endroit.
"""

#!/usr/bin/env python3
"""
Ouvre une boîte de dialogue pour choisir un fichier .docx, puis une seconde
pour choisir où sauvegarder le Markdown, et effectue la conversion via mammoth.
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox
from typing import Optional


def _creer_root() -> tk.Tk:
    """Crée et retourne une fenêtre tk cachée, mise au premier plan."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    return root


def select_docx() -> Optional[str]:
    """Ouvre un file dialog pour choisir un fichier .docx."""
    root = _creer_root()
    chemin = filedialog.askopenfilename(
        title="Sélectionnez un fichier Word (.docx)",
        filetypes=[("Documents Word", "*.docx"), ("Tous les fichiers", "*.*")],
    )
    root.destroy()
    return chemin if chemin else None


def select_output(proposition: str) -> Optional[str]:
    """Ouvre un file dialog pour choisir où sauvegarder le Markdown."""
    root = _creer_root()
    chemin = filedialog.asksaveasfilename(
        title="Enregistrer le Markdown sous...",
        defaultextension=".md",
        filetypes=[("Markdown", "*.md"), ("Tous les fichiers", "*.*")],
        initialfile=proposition,
    )
    root.destroy()
    return chemin if chemin else None


def convert_docx_to_markdown(docx_path: str) -> Optional[str]:
    """Convertit un fichier .docx en Markdown via mammoth."""
    try:
        import mammoth
    except ImportError:
        messagebox.showerror(
            "Erreur",
            "Le module 'mammoth' n'est pas installé.\n"
            "Exécutez : pip install mammoth",
        )
        return None

    with open(docx_path, "rb") as f:
        result = mammoth.convert_to_markdown(f)

    if result.messages:
        print("Messages mammoth :")
        for msg in result.messages:
            print(f"  [{msg.type}] {msg.message}")

    return result.value


def sauvegarder_markdown(contenu: str, chemin: str) -> bool:
    """Sauvegarde le contenu Markdown au chemin donné."""
    try:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(contenu)
        return True
    except OSError as e:
        messagebox.showerror(
            "Erreur d'écriture",
            f"Impossible d'écrire le fichier :\n{chemin}\n\n{e}",
        )
        return False


def main() -> None:
    print("=== Convertisseur .docx → Markdown ===\n")

    # 1. Choix du fichier source
    docx_path = select_docx()
    if not docx_path:
        print("Aucun fichier sélectionné. Annulation.")
        sys.exit(0)
    print(f"Source : {docx_path}")

    # 2. Conversion
    markdown = convert_docx_to_markdown(docx_path)
    if markdown is None:
        sys.exit(1)

    # 3. Choix de la destination
    base = os.path.splitext(os.path.basename(docx_path))[0]
    md_path = select_output(f"{base}.md")
    if not md_path:
        print("Sauvegarde annulée.")
        sys.exit(0)

    # 4. Écriture
    if not sauvegarder_markdown(markdown, md_path):
        sys.exit(1)

    print(f"Conversion réussie ! Fichier créé :\n  {md_path}")
    messagebox.showinfo(
        "Terminé",
        f"Conversion terminée avec succès !\n\nFichier créé :\n{md_path}",
    )


if __name__ == "__main__":
    main()

