from django.contrib import admin
from django import forms
from .models import Tache

@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display = ('titre', 'termine', 'cree_le')
    list_filter = ('termine', 'cree_le')
    search_fields = ('titre', 'description')
    ordering = ('-cree_le',)