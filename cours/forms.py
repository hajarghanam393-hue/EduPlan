from django import forms
from .models import Cours, Professeur, Classe


class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'description', 'professeur', 'classe', 'date_debut']
        widgets = {
            'date_debut': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'professeur': forms.Select(attrs={'class': 'form-select'}),
            'classe': forms.Select(attrs={'class': 'form-select'}),
        }


class RechercheForm(forms.Form):
    q = forms.CharField(
        required=False,
        label='Rechercher',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du cours...'})
    )
    professeur = forms.ModelChoiceField(
        queryset=Professeur.objects.all(),
        required=False,
        empty_label='Tous les professeurs',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    classe = forms.ModelChoiceField(
        queryset=Classe.objects.all(),
        required=False,
        empty_label='Toutes les classes',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date = forms.DateField(
        required=False,
        label='Date de début',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )