from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.template import context

from article.models import Article

# Create your views here.
def index(request):

    context = {
        'articles': Article.objects.all()
    }

    return render(request, 'article/index.html', context)

def detail(request, id):
    context = {
        'article': Article.objects.get(id=id)
    }

    return render(request, 'article/detail.html', context)

def create(request):
    if request.method == "POST":
        titre = request.POST.get('titre')
        quantite = request.POST.get('quantite')

        auteur = request.user

        Article.objects.create(titre=titre, quantite=quantite, auteur=auteur)
        return redirect('/')

    return render(request, 'article/create.html')

def edit(request, id):

    context = {
        'article': Article.objects.get(id=id)
    }

    if(request.method == 'POST'):
        titre = request.POST.get('titre')
        quantite = request.POST.get('quantite')

        Article.objects.filter(id=id).update(titre=titre, quantite=quantite)
        return redirect('/')

    return render(request, 'article/edit.html', context)

def delete(request, id):

    Article.objects.filter(id=id).delete()
    return redirect('/')


