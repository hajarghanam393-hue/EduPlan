from django.contrib import admin
from .models import Professeur, Classe, Cours


@admin.register(Professeur)
class ProfesseurAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'specialite', 'email')
    search_fields = ('nom', 'prenom', 'email')
    ordering = ('nom',)


@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ('nom_classe', 'niveau', 'effectif')
    search_fields = ('nom_classe', 'niveau')
    ordering = ('niveau', 'nom_classe')


@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('titre', 'professeur', 'classe', 'date_debut')
    list_filter = ('professeur', 'classe', 'date_debut')
    search_fields = ('titre', 'description')
    date_hierarchy = 'date_debut'
    ordering = ('date_debut',)