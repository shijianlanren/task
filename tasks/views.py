from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Task, Executor, Comment
from .forms import TaskForm, CommentForm, ExecutorForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('task_list')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('task_list')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'tasks/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


def is_manager(user):
    """Check if user is in Managers group"""
    return user.groups.filter(name='Managers').exists() or user.is_superuser


def can_edit_task(user, task):
    """Check if user can edit a task"""
    if user.is_superuser or is_manager(user):
        return True
    if task.created_by == user:
        return True
    return False


def can_delete_task(user):
    """Check if user can delete tasks"""
    return user.is_superuser or is_manager(user)


@login_required
def task_list(request):
    tasks = Task.objects.all()
    
    # Filter for executors - only show their assigned tasks
    if hasattr(request.user, 'executor_profile') and not is_manager(request.user):
        if not request.user.is_superuser:
            tasks = tasks.filter(executor=request.user.executor_profile)
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    
    # Filter by priority
    priority_filter = request.GET.get('priority', '')
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    
    paginator = Paginator(tasks, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'is_manager': is_manager(request.user),
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
        'current_status': status_filter,
        'current_priority': priority_filter,
    }
    return render(request, 'tasks/task_list.html', context)


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    comments = task.comments.all()
    
    # Comment form handling
    if request.method == 'POST' and 'add_comment' in request.POST:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully.')
            return redirect('task_detail', pk=pk)
    else:
        comment_form = CommentForm()
    
    context = {
        'task': task,
        'comments': comments,
        'comment_form': comment_form,
        'is_manager': is_manager(request.user),
        'can_edit': can_edit_task(request.user, task),
        'can_delete': can_delete_task(request.user),
    }
    return render(request, 'tasks/task_detail.html', context)


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            messages.success(request, 'Task created successfully.')
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm()
    
    context = {
        'form': form,
        'title': 'Create Task',
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/task_form.html', context)


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Check permission
    if not can_edit_task(request.user, task):
        messages.error(request, 'You do not have permission to edit this task.')
        return redirect('task_detail', pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully.')
            return redirect('task_detail', pk=pk)
    else:
        form = TaskForm(instance=task)
    
    context = {
        'form': form,
        'task': task,
        'title': 'Edit Task',
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/task_form.html', context)


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Check permission - only managers can delete
    if not can_delete_task(request.user):
        messages.error(request, 'You do not have permission to delete tasks.')
        return redirect('task_detail', pk=pk)
    
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully.')
        return redirect('task_list')
    
    context = {
        'task': task,
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/task_confirm_delete.html', context)


@login_required
def executor_list(request):
    executors = Executor.objects.all()
    
    context = {
        'executors': executors,
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/executor_list.html', context)


@login_required
def executor_detail(request, pk):
    executor = get_object_or_404(Executor, pk=pk)
    tasks = executor.tasks.all()
    
    context = {
        'executor': executor,
        'tasks': tasks,
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/executor_detail.html', context)


@login_required
def executor_create(request):
    # Only managers can create executors
    if not is_manager(request.user):
        messages.error(request, 'You do not have permission to create executors.')
        return redirect('executor_list')
    
    if request.method == 'POST':
        form = ExecutorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Executor created successfully.')
            return redirect('executor_list')
    else:
        form = ExecutorForm()
    
    context = {
        'form': form,
        'title': 'Create Executor',
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/executor_form.html', context)


@login_required
def executor_edit(request, pk):
    executor = get_object_or_404(Executor, pk=pk)
    
    # Only managers can edit executors
    if not is_manager(request.user):
        messages.error(request, 'You do not have permission to edit executors.')
        return redirect('executor_detail', pk=pk)
    
    if request.method == 'POST':
        form = ExecutorForm(request.POST, instance=executor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Executor updated successfully.')
            return redirect('executor_detail', pk=pk)
    else:
        form = ExecutorForm(instance=executor)
    
    context = {
        'form': form,
        'executor': executor,
        'title': 'Edit Executor',
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/executor_form.html', context)


@login_required
def executor_delete(request, pk):
    executor = get_object_or_404(Executor, pk=pk)
    
    # Only managers can delete executors
    if not is_manager(request.user):
        messages.error(request, 'You do not have permission to delete executors.')
        return redirect('executor_detail', pk=pk)
    
    if request.method == 'POST':
        executor.delete()
        messages.success(request, 'Executor deleted successfully.')
        return redirect('executor_list')
    
    context = {
        'executor': executor,
        'is_manager': is_manager(request.user),
    }
    return render(request, 'tasks/executor_confirm_delete.html', context)


@login_required
def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    task_pk = comment.task.pk
    
    # Only author or manager can delete comments
    if comment.author != request.user and not is_manager(request.user):
        messages.error(request, 'You do not have permission to delete this comment.')
        return redirect('task_detail', pk=task_pk)
    
    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Comment deleted successfully.')
    
    return redirect('task_detail', pk=task_pk)

