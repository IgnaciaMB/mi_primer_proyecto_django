from django.urls import path

from . import views


app_name = 'wiki'

urlpatterns = [
    path('', views.home, name='home'),
    path('iniciar-sesion/', views.login, name='login'),
    path('registro/', views.register, name='register'),
    path('recuperar-contrasena/', views.recover_password, name='recover_password'),
    path('mi-cuenta/', views.account, name='account'),
    path('foro/', views.forum, name='forum'),
    path('animales/', views.animals, name='animals'),
    path('armas/', views.weapons, name='weapons'),
    path('construcciones/', views.builds, name='builds'),
    path('consumibles/', views.consumables, name='consumables'),
    path('enemigos/', views.enemies, name='enemies'),
    path('flora/', views.flora, name='flora'),
    path('historia/', views.story, name='story'),
    path('logros/', views.achievements, name='achievements'),
    path('lugares/', views.places, name='places'),
]
