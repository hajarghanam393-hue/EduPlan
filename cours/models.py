from django.db import models


class Professeur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    class Meta:
        verbose_name = "Professeur"
        verbose_name_plural = "Professeurs"
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Classe(models.Model):
    nom_classe = models.CharField(max_length=100)
    niveau = models.CharField(max_length=100)
    effectif = models.PositiveIntegerField()

    class Meta:
        verbose_name = "Classe"
        verbose_name_plural = "Classes"
        ordering = ['niveau', 'nom_classe']

    def __str__(self):
        return f"{self.nom_classe} ({self.niveau})"


class Cours(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    professeur = models.ForeignKey(Professeur, on_delete=models.SET_NULL, null=True, related_name='cours')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='cours')
    date_debut = models.DateField()

    class Meta:
        verbose_name = "Cours"
        verbose_name_plural = "Cours"
        ordering = ['date_debut', 'titre']

    def __str__(self):
        return f"{self.titre} — {self.classe}"