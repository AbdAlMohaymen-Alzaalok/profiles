from django.db import models

class projects(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField()

    def __str__(self):
        return self.title

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')

    def __str__(self):
        return self.title

class Images(models.Model):
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name='images')
    image=models.ImageField(upload_to='project_images')
