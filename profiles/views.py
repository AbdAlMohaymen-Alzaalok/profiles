from django.shortcuts import render,get_object_or_404
from . import models


def main(request):
    projects=models.Project.objects.all()
    return render(request,'main.html',{
        'projects':projects
    })

def project(request,pid):
    project = get_object_or_404(models.Project, pk=pid)
    return render(request,'project.html',{
        'project':project
    })
