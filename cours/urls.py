from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('cours/', views.liste_cours, name='liste_cours'),
    path('cours/nouveau/', views.creer_cours, name='creer_cours'),
    path('cours/<int:pk>/', views.detail_cours, name='detail_cours'),
    path('cours/<int:pk>/modifier/', views.modifier_cours, name='modifier_cours'),
    path('cours/<int:pk>/supprimer/', views.supprimer_cours, name='supprimer_cours'),
    path('classes/', views.liste_classes, name='liste_classes'),
    path('classes/<int:pk>/calendrier/', views.calendrier_classe, name='calendrier_classe'),
    path('professeurs/', views.liste_professeurs, name='liste_professeurs'),
]