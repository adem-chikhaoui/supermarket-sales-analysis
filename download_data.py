"""
Script pour télécharger le dataset Supermarket Sales depuis Kaggle
"""
import kagglehub
import shutil
import os

# Télécharger le dataset
print("Téléchargement du dataset en cours...")
path = kagglehub.dataset_download("faresashraf1001/supermarket-sales")
print(f"Path to dataset files: {path}")

# Copier les fichiers CSV dans le dossier data/
data_folder = "data"
if not os.path.exists(data_folder):
    os.makedirs(data_folder)

# Trouver et copier tous les fichiers CSV
for file in os.listdir(path):
    if file.endswith('.csv'):
        source = os.path.join(path, file)
        destination = os.path.join(data_folder, file)
        shutil.copy2(source, destination)
        print(f"✓ Fichier copié: {file} -> {data_folder}/")

print("\nTéléchargement terminé!")
print(f"Les fichiers sont disponibles dans le dossier '{data_folder}/'")
