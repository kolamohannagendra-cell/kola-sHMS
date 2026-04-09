from django.urls import path
from .views import doctors_list,doctor_edit, doctor_create, doctor_delete
  
urlpatterns = [
    path('', doctors_list),
    path('create', doctor_create),
    path('<int:pk>/edit', doctor_edit),
    path('<int:pk>/delete', doctor_delete)
]

