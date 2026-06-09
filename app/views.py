from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
# colis data
colis_data = [
    "colis 1",
    "colis 2",
    "colis 3",
    "colis 4",
    "colis 5",
    "colis 6"
]
def home_page(request):
    nb_colis = len(colis_data)
    nom_entrepot = "ColisSpace"
    context = {
        'nb_colis':nb_colis,
        'nom_entrepot':nom_entrepot
    }
    return render(request, 'index.html', context=context)
def parcels_page(request):
    return render(request, 'parcels.html', context= {
        'colis' : colis_data
    })

def add_parcels_page(request):
    return render(request, 'add_parcels.html', context= {})