from django.shortcuts import render, redirect, get_object_or_404
from .models import Tache
from .forms import TacheForm

def liste_taches(request):
    """
    Liste toutes les tâches, ordonnées par date de création (les plus récentes d'abord).
    """
    taches = Tache.objects.all().order_by('-cree_le')
    return render(request, 'taches/tache_liste.html', {'taches': taches})

def creer_tache(request):
    if request.method == 'POST':
        form = TacheForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_taches')
    else:
        form = TacheForm()
    return render(request, 'taches/tache_form.html', {'form': form})

def modifier_tache(request, pk):
    tache = get_object_or_404(Tache, pk=pk)
    if request.method == 'POST':
        form = TacheForm(request.POST, instance=tache)
        if form.is_valid():
            form.save()
            return redirect('liste_taches')
    else:
        form = TacheForm(instance=tache)
    return render(request, 'taches/tache_form.html', {
        'form': form,
        'modification': True
    })

def supprimer_tache(request, pk):
    """
    Supprime une tâche après confirmation de l'utilisateur.
    """
    tache = get_object_or_404(Tache, pk=pk)
    
    if request.method == 'POST':
        tache.delete()
        return redirect('liste_taches')
    
    return render(request, 'taches/tache_confirm_delete.html', {'tache': tache})


