import shutil
import os

def copier_fichier(source, destination):
    """
    Copie un fichier d'un dossier vers un autre.
    :param source: chemin complet du fichier source
    :param destination: chemin complet du fichier destination (ou dossier)
    """
    try:
        # Vérifier si le fichier source existe
        if not os.path.isfile(source):
            raise FileNotFoundError(f"Le fichier source '{source}' n'existe pas.")

        # Si destination est un dossier, ajouter le nom du fichier
        if os.path.isdir(destination):
            destination = os.path.join(destination, os.path.basename(source))

        # Créer le dossier cible si nécessaire
        os.makedirs(os.path.dirname(destination), exist_ok=True)

        # Copier le fichier avec ses métadonnées (date, permissions)
        shutil.copy2(source, destination)
        print(f"✅ Fichier copié avec succès vers : {destination}")

    except PermissionError:
        print("❌ Permission refusée. Vérifiez vos droits d'accès.")
    except FileNotFoundError as e:
        print(f"❌ {e}")
    except Exception as e:
        print(f"❌ Erreur inattendue : {e}")


