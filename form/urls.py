from form import views
from django.urls import path
urlpatterns = [
    path('', views.home, name='home'),
    path('apply/', views.apply, name='apply'),
]