from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import TaskViewSet, ExecutorViewSet, CommentViewSet, UserViewSet

router = DefaultRouter()
router.register(r'tasks', TaskViewSet)
router.register(r'executors', ExecutorViewSet)
router.register(r'comments', CommentViewSet)
router.register(r'users', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

