from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task, Executor, Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']


class ExecutorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), 
        source='user', 
        write_only=True
    )

    class Meta:
        model = Executor
        fields = ['id', 'user', 'user_id', 'department', 'phone', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'task', 'author', 'content', 'created_at', 'updated_at']
        read_only_fields = ['author', 'created_at', 'updated_at']


class TaskSerializer(serializers.ModelSerializer):
    executor = ExecutorSerializer(read_only=True)
    executor_id = serializers.PrimaryKeyRelatedField(
        queryset=Executor.objects.all(),
        source='executor',
        write_only=True,
        required=False,
        allow_null=True
    )
    created_by = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'status', 'priority',
            'executor', 'executor_id', 'created_by', 'due_date',
            'created_at', 'updated_at', 'comments'
        ]
        read_only_fields = ['created_by', 'created_at', 'updated_at']


class TaskListSerializer(serializers.ModelSerializer):
    """Simplified serializer for list view"""
    executor = ExecutorSerializer(read_only=True)
    created_by = UserSerializer(read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'status', 'priority',
            'executor', 'created_by', 'due_date', 'created_at'
        ]

