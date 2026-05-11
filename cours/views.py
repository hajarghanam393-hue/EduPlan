from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Cours, Professeur, Classe
from .forms import CoursForm, RechercheForm

def accueil(request):
    context = {
        'total_cours': Cours.objects.count(),
        'total_professeurs': Professeur.objects.count(),
        'total_classes': Classe.objects.count(),
        'cours_recents': Cours.objects.select_related('professeur', 'classe').order_by('date_debut')[:5],
    }
    return render(request, 'cours/accueil.html', context)


def liste_cours(request):
    form = RechercheForm(request.GET or None)
    cours_qs = Cours.objects.select_related('professeur', 'classe').all()

    if form.is_valid():
        q = form.cleaned_data.get('q')
        professeur = form.cleaned_data.get('professeur')
        classe = form.cleaned_data.get('classe')
        date = form.cleaned_data.get('date')

        if q:
            cours_qs = cours_qs.filter(titre__icontains=q)
        if professeur:
            cours_qs = cours_qs.filter(professeur=professeur)
        if classe:
            cours_qs = cours_qs.filter(classe=classe)
        if date:
            cours_qs = cours_qs.filter(date_debut=date)

    return render(request, 'cours/liste_cours.html', {'cours': cours_qs, 'form': form})


def detail_cours(request, pk):
    cours = get_object_or_404(Cours.objects.select_related('professeur', 'classe'), pk=pk)
    return render(request, 'cours/detail_cours.html', {'cours': cours})


def creer_cours(request):
    form = CoursForm(request.POST or None)
    if form.is_valid():
        cours = form.save()
        messages.success(request, f'Le cours « {cours.titre} » a été créé avec succès.')
        return redirect('liste_cours')
    return render(request, 'cours/form_cours.html', {'form': form, 'titre': 'Ajouter un cours'})


def modifier_cours(request, pk):
    cours = get_object_or_404(Cours, pk=pk)
    form = CoursForm(request.POST or None, instance=cours)
    if form.is_valid():
        form.save()
        messages.success(request, f'Le cours « {cours.titre} » a été modifié.')
        return redirect('liste_cours')
    return render(request, 'cours/form_cours.html', {'form': form, 'titre': 'Modifier le cours', 'cours': cours})


def supprimer_cours(request, pk):
    cours = get_object_or_404(Cours, pk=pk)
    if request.method == 'POST':
        titre = cours.titre
        cours.delete()
        messages.success(request, f'Le cours « {titre} » a été supprimé.')
        return redirect('liste_cours')
    return render(request, 'cours/confirmer_suppression.html', {'cours': cours})


def calendrier_classe(request, pk):
    classe = get_object_or_404(Classe, pk=pk)
    cours_qs = Cours.objects.filter(classe=classe).select_related('professeur').order_by('date_debut')
    return render(request, 'cours/calendrier_classe.html', {'classe': classe, 'cours': cours_qs})


def liste_professeurs(request):
    professeurs = Professeur.objects.all()
    return render(request, 'cours/liste_professeurs.html', {'professeurs': professeurs})


def liste_classes(request):
    classes = Classe.objects.all()
    return render(request, 'cours/liste_classes.html', {'classes': classes})