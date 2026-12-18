from django.contrib import admin
from . import models

@admin.register(models.projects)
class AdminProjects(admin.ModelAdmin):
    list_per_page = 6

@admin.register(models.Project)
class AdminProject(admin.ModelAdmin):
    list_per_page = 6

@admin.register(models.Images)
class AdminImages(admin.ModelAdmin):
    list_per_page = 6