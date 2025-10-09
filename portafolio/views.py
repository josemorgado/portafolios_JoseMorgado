from django.shortcuts import render
from .models import Project
from django.utils import translation

# Create your views here.


def home(request):
    '''
    from django.utils import translation
    user_language = 'en'
    translation.activate(user_language)
    request.session['django_language'] = user_language
    '''  
    if 'django_language' in request.session:
        del request.session['django_language']
    projects = Project.objects.all()    
    return render(request, "home.html", {"projects": projects})
