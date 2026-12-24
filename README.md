# Mémoire LaTeX — Étude et valorisation d'un produit halieutique

![LaTeX](https://img.shields.io/badge/LaTeX-TeX-008080?logo=latex&logoColor=white)
![Licence](https://img.shields.io/badge/licence-travail%20acad%C3%A9mique-lightgrey)

Bienvenue. Ce dépôt contient un mémoire universitaire complet, écrit en **LaTeX**,
qui se compile en un document PDF prêt à imprimer. Les figures, les annexes et les
archives de sauvegarde sont incluses. Le but de ce fichier est simple : vous permettre,
même si vous n'avez **jamais** touché à LaTeX, de télécharger, ouvrir, modifier et
recompiler ce document de bout en bout.

---

## 1. Le travail en un paragraphe

Ce mémoire porte sur l'étude, le contrôle de qualité et la valorisation d'un produit
halieutique, réalisée dans le cadre d'un stage d'insertion professionnelle au sein d'un
laboratoire de valorisation et de contrôle de qualité. Le travail s'articule autour d'une
démarche expérimentale complète : caractérisation de la matière première, suivi de
paramètres physico-chimiques et microbiologiques, analyse des résultats à l'aide de
figures et de tableaux, puis discussion critique au regard de la littérature scientifique
et des normes en vigueur. L'objectif est double : d'une part produire une connaissance
rigoureuse et reproductible sur le produit étudié, d'autre part proposer des
recommandations concrètes de transformation et de conservation. Les résultats sont
présentés dans trois chapitres qui suivent la logique classique d'un mémoire scientifique
— revue de la littérature, matériel et méthodes, résultats et discussion — et sont
complétés par une introduction générale, des pages préliminaires, une conclusion et des
annexes. Ce dépôt en donne la version intégrale, sources LaTeX comprises, afin que le
document reste modifiable, vérifiable et reproductible par toute personne qui le consulte.

---

## 2. À qui s'adresse ce dépôt

- **Débutant total** : suivez la section « Tutoriel de bout en bout » pas à pas. Vous
  n'avez besoin d'aucune connaissance préalable en programmation.
- **Codeur / étudiant** : allez directement à la section « Structure du projet » et
  « Compilation ».
- **Lecteur pressé** : le PDF final se trouve dans le dossier, ouvrez-le directement.

---

## 3. Structure du projet

| Fichier / dossier | Rôle |
|---|---|
| `main.tex` | **Point d'entrée.** C'est le fichier qui assemble tout et produit le PDF. |
| `configuration.tex` | Réglages de mise en forme (marges, polices, espacements, packages). |
| `pages_preliminaires.tex` | Page de garde, remerciements, sommaire, listes. |
| `certification.tex` | Page de certification et signatures. |
| `introduction_generale.tex` | Introduction générale du mémoire. |
| `chapitre1.tex` | Chapitre 1 — revue de la littérature. |
| `chapitre2.tex` | Chapitre 2 — matériel et méthodes. |
| `chapitre3.tex` | Chapitre 3 — résultats et discussion. |
| `PARTIE2.tex`, `partie2_contenu.tex` | Contenu additionnel de la partie 2. |
| `annexes.tex` | Annexes. |
| `*.png`, `*.jpg` | Figures, photos et graphiques. |
| `*.pdf` | Documents annexes et versions PDF. |
| `*.rar` | Archives de sauvegarde (fichiers Word/PowerPoint d'origine). |

> Astuce : vous n'avez presque jamais besoin de toucher `configuration.tex`. Pour écrire
> du texte normal, ouvrez le chapitre concerné et modifiez-le.

---

## 4. Comprendre LaTeX en 3 idées

1. **Un fichier `.tex` est du texte avec des balises.** Comme le HTML, mais pour des
   documents. `\section{Titre}` crée un titre, `\textbf{gras}` met en gras.
2. **On « compile » pour obtenir un PDF.** Un logiciel lit le `.tex` et fabrique le PDF.
   Le `.tex` reste toujours la source modifiable.
3. **`main.tex` appelle les autres fichiers.** Il ne contient pas tout : il assemble les
   chapitres avec des commandes du type `\input{chapitre1}`.

---

## 5. Tutoriel de bout en bout (débutant total)

Suivez ces étapes dans l'ordre. Comptez environ 30 minutes la première fois.

### Étape 1 — Télécharger le projet

Deux méthodes, choisissez-en une.

**Méthode A — sans logiciel (la plus simple)**
1. En haut de cette page, cliquez sur le bouton vert **Code**.
2. Cliquez sur **Download ZIP**.
3. Décompressez le fichier `.zip` quelque part, par exemple sur le Bureau.

**Méthode B — avec Git (si vous êtes à l'aise)**
```bash
git clone https://github.com/c37950803-bit/memoire-sack.git
cd memoire-sack
```

### Étape 2 — Installer un compilateur LaTeX

Un compilateur est le logiciel qui transforme le `.tex` en PDF.

- **Windows** : installez **MiKTeX** depuis <https://miktex.org/download>.
  Cliquez sur « Next » à chaque étape, gardez les options par défaut.
- **macOS** : installez **MacTeX** depuis <https://tug.org/mactex/>.
- **Linux (Debian/Ubuntu)** :
  ```bash
  sudo apt update
  sudo apt install texlive-full
  ```

Vérifiez que l'installation a réussi en ouvrant un terminal (ou « Invite de commandes »)
et en tapant :
```bash
pdflatex --version
```
Si un numéro de version s'affiche, c'est bon.

### Étape 3 — Ouvrir le projet dans une application

Vous pouvez écrire du LaTeX dans un simple éditeur de texte, mais un éditeur dédié est
plus confortable.

- **Le plus recommandé : Overleaf.** Allez sur <https://overleaf.com>, créez un compte
  gratuit, cliquez sur **New Project → Upload Project** et envoyez le `.zip` téléchargé à
  l'étape 1. Overleaf compile tout seul : rien à installer. C'est la voie la plus rapide
  pour un débutant.
- **En local :** installez **TeXstudio** (<https://texstudio.org>), puis ouvrez le fichier
  `main.tex` avec TeXstudio.

### Étape 4 — Compiler (fabriquer le PDF)

**Avec Overleaf** : cliquez sur le bouton vert **Recompile**. Le PDF apparaît à droite.

**En local (terminal)** : placez-vous dans le dossier du projet, puis lancez :
```bash
pdflatex main.tex
pdflatex main.tex
```

> **Pourquoi deux fois ?** Le premier passage lit le texte, le second remplit la table des
> matières, les références et les numéros de page. C'est normal et nécessaire.

Un fichier **`main.pdf`** apparaît dans le dossier. Ouvrez-le : c'est votre mémoire.

### Étape 5 — Modifier un texte

1. Ouvrez le chapitre voulu (par exemple `chapitre1.tex`) dans votre éditeur.
2. Changez le texte entre les balises. Exemple :
   ```latex
   \section{Ma nouvelle section}
   Ici, j'écris mon paragraphe en français normal.
   ```
3. Enregistrez, puis recompilez (Étape 4). Le PDF se met à jour.

### Étape 6 — Ajouter une image

1. Copiez votre image (par exemple `photo.png`) dans le dossier du projet.
2. Dans le chapitre, ajoutez :
   ```latex
   \begin{figure}[h]
     \centering
     \includegraphics[width=0.8\textwidth]{photo.png}
     \caption{Légende de mon image}
     \label{fig:photo}
   \end{figure}
   ```
3. Recompilez. L'image apparaît dans le PDF.

### Étape 7 — Envoyer vos changements sur GitHub (optionnel)

Si vous voulez sauvegarder en ligne :
```bash
git add .
git commit -m "Décris ici ce que tu as changé"
git push
```

---

## 6. Problèmes fréquents (et solutions)

| Message d'erreur | Cause probable | Solution |
|---|---|---|
| `File 'xxx.sty' not found` | Un package manque | MiKTeX le propose : cliquez « Install ». Sur Linux : `sudo apt install texlive-full`. |
| `Undefined control sequence` | Faute de frappe dans une balise | Vérifiez l'orthographe de la commande, souvent une majuscule manquante. |
| `Missing $ inserted` | Un symbole mathématique hors mode math | Entourez l'expression de `$...$`. |
| Table des matières vide | Un seul passage de compilation | Recompilez une deuxième fois. |
| Image absente du PDF | Chemin ou extension incorrect | Vérifiez le nom exact du fichier, placé dans le même dossier. |

> Règle d'or : **lisez la toute première erreur**, pas la dernière. La première indique
> souvent la vraie cause ; les suivantes sont des conséquences.

---

## 7. Bonnes pratiques pour codeurs

- **Ne modifiez jamais `main.pdf` à la main** : il est régénéré à chaque compilation.
- **Un chapitre par fichier** : gardez l'organisation actuelle, c'est plus lisible.
- **Versionnez souvent** : un commit après chaque partie terminée.
- **Commits clairs** : « Correction tableau chapitre 3 » vaut mieux que « maj ».
- **Sauvegardez les `.rar`** : ils contiennent les fichiers Word/PowerPoint d'origine.

---

## 8. Prérequis techniques

- Un compilateur LaTeX : MiKTeX, MacTeX, TeX Live, ou Overleaf (en ligne).
- Un éditeur : TeXstudio, VS Code avec l'extension LaTeX Workshop, ou Overleaf.
- Optionnel : Git pour le versionnage.

---

## 9. Licence et usage

Ce dépôt est un travail académique. Vous pouvez le lire, l'étudier et vous en inspirer
pour apprendre LaTeX. Merci de ne pas réutiliser le contenu scientifique sans citer sa
source.
