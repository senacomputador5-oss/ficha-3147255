from django.contrib import admin
from django.urls import path
from tareas import views

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # Página principal
    path("", views.home, name="home"),
    path("inscripcion/", views.inscripcion, name="inscripcion"),
    
    # Tareas
    path("tareas/", views.tareas, name="tareas"),
    path("tareas/completadas/", views.tareas_completadas, name="tareas_completadas"),
    path("tareas/crear_tareas/", views.crear_tareas, name="crear_tareas"),  
    path("tareas/<int:task_id>/", views.detalle_tarea, name="detalle_tarea"),
    path("tareas/<int:task_id>/completar/", views.completar, name="completar"),
    path("tareas/<int:task_id>/eliminar/", views.eliminar, name="eliminar"),
    
    # Autenticación
    path("signin/", views.signin, name="login"),
    path("logout/", views.signout, name="cerrar"),
]
