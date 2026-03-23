from django.shortcuts import render
from .models import User
from django.urls import reverse_lazy

from django.views.generic.edit import UpdateView, DeleteView, CreateView 
from django.views.generic import ListView, DetailView

# Create your views here.

class UserListView(ListView):
    model = User
    template_name = "user_list.html"

class UserDetailView(DetailView):
    model = User
    template_name = "user_detail.html"

class UserCreateView(CreateView):
    model = User
    fields = ["name","age","email"]
    template_name = "user_create.html"
    success_url = reverse_lazy("user_list")
class UserUpdateView(UpdateView):
    model = User
    fields = ["name","age","email"]
    template_name = "user_update.html"
    success_url = reverse_lazy("user_list")

class UserDeleteView(DeleteView):
    model = User
    template_name = "user_delete.html"
    success_url = reverse_lazy("user_list")


    

