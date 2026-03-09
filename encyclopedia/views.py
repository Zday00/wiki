from django.shortcuts import render
from . import util
import markdown2
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Cette entrée n'existe pas."
        })
    
    # On convertit le Markdown en HTML
    content_html = markdown2.markdown(content)
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content_html  # On envoie le HTML converti
    })

from django.shortcuts import render, redirect # Assure-toi d'avoir importé redirect

def search(request):
    # On récupère ce que l'utilisateur a tapé (le 'q' vient du name="q" de l'input)
    query = request.GET.get('q', '')
    
    # On récupère toutes les entrées existantes
    all_entries = util.list_entries()
    
    # Cas 1 : Match exact (on compare tout en minuscule pour être souple)
    if query.lower() in [entry.lower() for entry in all_entries]:
        return redirect("entry", title=query)
    
    # Cas 2 : Recherche de sous-chaîne
    # On crée une liste de toutes les entrées qui contiennent le mot tapé
    results = [entry for entry in all_entries if query.lower() in entry.lower()]
    
    return render(request, "encyclopedia/search.html", {
        "results": results,
        "query": query
    })

def new_page(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        
        # Vérifier si l'article existe déjà
        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/error.html", {
                "message": "Une page avec ce titre existe déjà."
            })
        
        # Sauvegarder l'entrée
        util.save_entry(title, content)
        return redirect("entry", title=title)
        
    return render(request, "encyclopedia/new_page.html")

def edit_page(request, title):
    if request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(title, new_content)
        return redirect("entry", title=title)

    # Si c'est en GET, on récupère le contenu actuel pour le mettre dans le textarea
    content = util.get_entry(title)
    return render(request, "encyclopedia/edit_page.html", {
        "title": title,
        "content": content
    })


def random_page(request):
    entries = util.list_entries()
    # Choisir un nom d'article au hasard dans la liste
    selected_page = random.choice(entries)
    # Rediriger l'utilisateur vers la vue 'entry' de cet article
    return redirect("entry", title=selected_page)