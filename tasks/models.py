from django.db import models
from django.contrib.auth.models import User

class Cathegory(models.Model):
    name = models.CharField(max_length=100,unique=True, verbose_name="Nom")

    color = models.CharField(max_length=7,default="#3B82F6",verbose_name="Couleur")

    create_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["name"]
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.name
        

class Task(models.Model):
    class Priority(models.TextChoices):
        Low = "LOW", "Faible"
        MEDIUM = "MEDIUM", "Moyenne"
        HIGH = "HIGH", "Elevée"

    class Status(models.TextChoices):
        TODO = "TODO", "A faire"
        IN_PROGRESS = "IN_PROGRESS", 'En cours'
        DONE = "DONE", "Terminée"

    title = models.CharField(max_length=200,verbose_name="Titre")

    description = models.TextField(blank=True, verbose_name="Titre")

    due_date = models.DateField(
        verbose_name="Date d'écheance"
    )

    priority = models.CharField(max_length=15,choices=Priority.choices,default=Priority.MEDIUM,verbose_name="Priorité")

    status = models.CharField(max_length=20,choices=Status.choices,default=Status.TODO,verbose_name="Statut")

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE, related_name="tasks"
    ) 

    category = models.ForeignKey(Cathegory, on_delete=models.SET_NULL, null=True, blank=True,related_name="tasks") 

    created_at = models.DateTimeField(auto_now_add=True)    

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["due_date", "-created_at"]
        verbose_name = "Tâche"
        verbose_name_plural = "tâches"

    def __str__(self):
        return self.title    
