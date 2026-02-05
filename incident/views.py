from django.contrib.auth.models import User
from django.contrib.auth.views import login_required
from django.shortcuts import redirect, render
from django.utils.timezone import now

from .forms import IncidentForm
from incident.models import Categories, Incidents, Priorites

# Create your views here.


def index(request):

    context = {
        "incidents": Incidents.objects.all()
    }

    return render(request, 'incident/index.html', context)

def show(request, id):

    context = {
        'incident': Incidents.objects.get(id=id)
    }

    return render(request, 'incident/show.html', context)

def create(request):

    

    if request.method == "POST":
        form = IncidentForm(request.POST)

        if(form.is_valid):
            incident = form.save(commit=False)
            incident.auteur=request.user

            incident.save()

            return redirect('/')
    else:
        form = IncidentForm()

    context = {
        'form': form
    }
    return render(request, 'incident/create.html', context)

def update(request, id):
    incident = Incidents.objects.get(id=id)


    if request.method == "POST":
        form = IncidentForm(request.POST, instance=incident)

        if(form.is_valid):
            incident = form.save()

            incident.save()

            return redirect('/')
    else:
        form = IncidentForm(instance=incident)

    context = {
        'form': form
    }
    
    return render(request, 'incident/edit.html', context)

def encour(request, id):

    if request.method == 'POST':
        technicien = request.user
        statut = 2

        Incidents.objects.filter(id=id).update(technicien=technicien, statut=statut)

        return redirect('/')

def resolution(request, id):

    context = {
        'incident': Incidents.objects.get(id=id),
        'user': request.user
    }
    if request.method == 'POST':
        conseil = request.POST.get('conseil')
        solution = request.POST.get('solution')
        statut = 3
        ended_at = now()

        Incidents.objects.filter(id=id).update(conseil=conseil, solution=solution, statut=statut, ended_at=ended_at)

        return redirect('/')
    
    return render(request, 'incident/resolution.html', context)

def cloture(request, id):
    context = {
        'incident': Incidents.objects.get(id=id),
        'user': request.user
    }
    return render(request, 'incident/cloture.html', context)

def clotureAccepte(request, id):

    if request.method == 'POST':
        statut = 4
        ended_at = now()

        Incidents.objects.filter(id=id).update(statut=statut, ended_at=ended_at)

        return redirect('/')

def clotureRejete(request, id):

    if request.method == 'POST':
        statut = 'En attente'
        # problème
        ended_at = now()

        Incidents.objects.filter(id=id).update(statut=statut, ended_at=ended_at)
        return redirect('/')