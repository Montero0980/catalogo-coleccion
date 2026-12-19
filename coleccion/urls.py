from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_piezas, name='lista_piezas'),
    path('pieza/<int:pk>/', views.detalle_pieza, name='detalle_pieza'),
    path('pieza/nueva/', views.crear_pieza, name='crear_pieza'),
    path('pieza/<int:pk>/editar/', views.editar_pieza, name='editar_pieza'),
    path('pieza/<int:pk>/eliminar/', views.eliminar_pieza, name='eliminar_pieza'),
]
