from django import forms
from django.contrib.auth.models import User
from .models import Task, Executor, Comment


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority', 'executor', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Add a comment...'}),
        }


class ExecutorForm(forms.ModelForm):
    class Meta:
        model = Executor
        fields = ['user', 'department', 'phone']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show users who don't have an executor profile yet
        if self.instance.pk:
            # When editing, include the current user
            self.fields['user'].queryset = User.objects.filter(
                executor_profile__isnull=True
            ) | User.objects.filter(pk=self.instance.user.pk)
        else:
            # When creating, only show users without executor profile
            self.fields['user'].queryset = User.objects.filter(executor_profile__isnull=True)

