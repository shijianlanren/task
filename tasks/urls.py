from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Tasks
    path('', views.task_list, name='task_list'),
    path('tasks/', views.task_list, name='task_list_alt'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('tasks/<int:pk>/edit/', views.task_edit, name='task_edit'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    
    # Executors
    path('executors/', views.executor_list, name='executor_list'),
    path('executors/create/', views.executor_create, name='executor_create'),
    path('executors/<int:pk>/', views.executor_detail, name='executor_detail'),
    path('executors/<int:pk>/edit/', views.executor_edit, name='executor_edit'),
    path('executors/<int:pk>/delete/', views.executor_delete, name='executor_delete'),
    
    # Comments
    path('comments/<int:pk>/delete/', views.comment_delete, name='comment_delete'),
]

