from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Job
from .forms import JobForm


@login_required
def job_list(request):
    all_jobs = Job.objects.filter(user=request.user)
    jobs = all_jobs.order_by('-applied_date')

    query = request.GET.get('q', '')
    status = request.GET.get('status', '')

    if query:
        jobs = jobs.filter(company__icontains=query) | jobs.filter(role__icontains=query)
    if status:
        jobs = jobs.filter(status=status)

    counts = {
        'total': all_jobs.count(),
        'applied': all_jobs.filter(status='Applied').count(),
        'interview': all_jobs.filter(status='Interview').count(),
        'offer': all_jobs.filter(status='Offer').count(),
        'rejected': all_jobs.filter(status='Rejected').count(),
    }

    context = {
        'jobs': jobs,
        'query': query,
        'status': status,
        'status_choices': Job.STATUS_CHOICES,
        'counts': counts,
    }
    return render(request, 'application/job_list.html', context)


@login_required
def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'application/add_job.html', {'form': form})


@login_required
def edit_job(request, id):
    job = get_object_or_404(Job, id=id, user=request.user)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobForm(instance=job)
    return render(request, 'application/add_job.html', {'form': form})


@login_required
def delete_job(request, id):
    job = get_object_or_404(Job, id=id, user=request.user)
    if request.method == 'POST':
        job.delete()
    return redirect('job_list')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('job_list')
    else:
        form = UserCreationForm()
    return render(request, 'application/signup.html', {'form': form})