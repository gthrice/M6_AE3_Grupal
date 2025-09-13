from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def lista_recetas(request):
    return render(request, 'lista_recetas.html')

def contacto(request):
    return render(request, 'contacto.html')