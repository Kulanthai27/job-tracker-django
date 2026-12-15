from django.shortcuts import render
from .models import Job

def job_list(request):
    jobs=Job.objects.all().order_by('-applied_date')
    return render(request, 'application/job_list.html', {'jobs': jobs})