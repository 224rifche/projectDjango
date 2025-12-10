from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.ContactView.as_view(), name='index'),
    path('success/', views.ContactSuccessView.as_view(), name='success'),
]
