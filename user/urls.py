from django.urls import path
from .views import UserListView,UserCreateView,UserUpdateView,UserDetailView,UserDeleteView
urlpatterns = [
    
    path('user_list/',UserListView.as_view(), name ="user_list"),
    path("user_create/",UserCreateView.as_view(), name = "user_create"),
    path("user_update/<int:pk>",UserUpdateView.as_view(), name="user_update"),
    path("user_detail/<int:pk>",UserDetailView.as_view(), name="user_detail"),
    path("user_delete/<int:pk>",UserDeleteView.as_view(),name="user_delete")
]
