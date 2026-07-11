from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_alumni, name='list_alumni'),
    path('tambah/', views.tambah_alumni, name='tambah_alumni'),
    path('edit/<int:pk>/', views.edit_alumni, name='edit_alumni'),
    path('hapus/<int:pk>/', views.hapus_alumni, name='hapus_alumni'),
]
