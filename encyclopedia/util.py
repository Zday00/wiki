import re

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage


def list_entries():
    """
    Returns a list of all names of encyclopedia entries.
    """
    _, filenames = default_storage.listdir("entries")
    return list(sorted(re.sub(r"\.md$", "", filename)
                for filename in filenames if filename.endswith(".md")))


def save_entry(title, content):
    """
    Sauvegarde une entrée en forçant l'encodage UTF-8 pour les accents.
    """
    filename = f"entries/{title}.md"
    if default_storage.exists(filename):
        default_storage.delete(filename)
    # .encode("utf-8") transforme le texte en format universel
    default_storage.save(filename, ContentFile(content.encode("utf-8")))


def get_entry(title):
    """
    Récupère une entrée et la décode correctement.
    """
    try:
        f = default_storage.open(f"entries/{title}.md")
        # .decode("utf-8") permet de lire les accents comme le 'é' ou 'è'
        return f.read().decode("utf-8")
    except FileNotFoundError:
        return None