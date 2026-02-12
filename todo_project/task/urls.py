from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name ="task_list"),
    path('add/', views.add_task, name='add_task'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('done/<int:pk>/', views.mark_as_done, name='mark_as_done'),
    path('undone/<int:pk>/', views.mark_as_undone, name='mark_as_undone'),
    path('edit/<int:pk>/', views.task_edit, name='task_edit'),  
]