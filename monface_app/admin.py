from django.contrib import admin
from .models import Etudiant, Employe, Publication

admin.site.register(Etudiant)
admin.site.register(Employe)

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('auteur', 'contenu', 'date_publication')
    list_filter = ('date_publication',)