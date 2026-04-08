from django.http import HttpResponse
from django.shortcuts import render
from .models import Parcels


from .forms import RegisterParcelForm


# Create your views here.
colis_dt = [f"Colis {i}" for i in range(1, 6)]


def home(request):
     # info sur l'entreprise
     contexte = {
          'nb_colis':len(Parcels.objects.all()), 
          'nom_entrepot': 'GravEntrepot',
          }
     return render(request, 'home.html', context=contexte)


# Ajout de page parcelles
def parcels_page(request):
     return render(request, 'parcels.html', context={'colis': Parcels.objects.all()})

# formulaire de demande de parcels
def add_parcel_page(request):
     
     if request.method == 'POST':
          form = RegisterParcelForm(request.POST)
          if form.is_valid():
               form.save() # insertion dans la base
               return HttpResponse("Formulaire enregistrer avec succès")
          
     form = RegisterParcelForm
     return render(request, 'add_parcels.html', context={'form': form})
     
# Suivre un colis par son id
def tracking_page(request):
     parcel = None
     error = None
     if request.method == "POST":
          tracking_no = request.POST.get('tracking_no')
          try:
               parcel = Parcels.objects.get(tracking=tracking_no)
          except Parcels.DoesNotExist:
               error = f"Aucun colis trouvé avec ce {tracking_no}"
     return render(request, 'tracking.html', {"parcel": parcel, "error": error})
