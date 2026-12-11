from django.db import models

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    date_inscription = models.DateTimeField(auto_now_add=True)
    amis = models.ManyToManyField('self', blank=True, symmetrical=True)

    def __str__(self):
        return self.username

class Etudiant(User):
    cne = models.CharField(max_length=20, unique=True)
    filiere = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.username} - {self.filiere}"

class Employe(User):
    somme = models.CharField(max_length=20, unique=True)
    departement = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.username} - {self.departement}"

class Publication(models.Model):
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.auteur.username} : {self.contenu[:30]}"