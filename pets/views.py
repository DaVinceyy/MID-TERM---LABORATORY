from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Pet

class PetListView(ListView):
    model = Pet
    template_name = 'pets/pet_list.html'
    context_object_name = 'pets'

class PetDetailView(DetailView):
    model = Pet
    template_name = 'pets/pet_detail.html'

class PetCreateView(CreateView):
    model = Pet
    template_name = 'pets/pet_form.html'
    fields = ['name', 'breed', 'age', 'owner']
    success_url = reverse_lazy('pet_list')

class PetUpdateView(UpdateView):
    model = Pet
    template_name = 'pets/pet_form.html'
    fields = ['name', 'breed', 'age', 'owner']
    success_url = reverse_lazy('pet_list')

class PetDeleteView(DeleteView):
    model = Pet
    template_name = 'pets/pet_confirm_delete.html'
    success_url = reverse_lazy('pet_list')
