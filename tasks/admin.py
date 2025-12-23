from django.contrib import admin
from .models import Task, Executor, Comment


@admin.register(Executor)
class ExecutorAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'phone', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'department']
    list_filter = ['department', 'created_at']


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ['author', 'created_at']


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'priority', 'executor', 'created_by', 'due_date', 'created_at']
    list_filter = ['status', 'priority', 'created_at', 'due_date']
    search_fields = ['title', 'description']
    raw_id_fields = ['executor', 'created_by']
    date_hierarchy = 'created_at'
    inlines = [CommentInline]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['task', 'author', 'content_preview', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['content', 'task__title', 'author__username']
    raw_id_fields = ['task', 'author']

    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'

