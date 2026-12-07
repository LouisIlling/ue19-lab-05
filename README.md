# ue19-lab-05 – Random Joke

Petite application Python 3 qui interroge l'API publique
[Official Joke API](https://official-joke-api.appspot.com/random_joke)
et affiche une blague aléatoire (question + chute).

## Fonctionnalités
- Appel HTTP à l'API avec la librairie `requests` (timeout de 10 s)
- Affichage de la blague dans le terminal
- Gestion des erreurs réseau / HTTP (code de sortie 1)

## Prérequis
- Python 3.10+ **ou** Docker

## Installation et lancement (Python)
```bash
git clone https://github.com/LouisIlling/ue19-lab-05.git
cd ue19-lab-05
pip install -r requirements.txt
python app.py
```

## Lancement avec Docker
```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Image publiée
L'image est construite, scannée (Trivy) et publiée automatiquement sur
GitHub Packages (`ghcr.io`) à chaque push sur `main`.
