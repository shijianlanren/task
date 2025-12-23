from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from tasks.models import Task, Executor, Comment


class Command(BaseCommand):
    help = 'Set up permission groups for the task management system'

    def handle(self, *args, **options):
        # Create Managers group with full permissions
        managers_group, created = Group.objects.get_or_create(name='Managers')
        if created:
            self.stdout.write(self.style.SUCCESS('Created "Managers" group'))
        else:
            self.stdout.write('Managers group already exists')

        # Create Executors group with limited permissions
        executors_group, created = Group.objects.get_or_create(name='Executors')
        if created:
            self.stdout.write(self.style.SUCCESS('Created "Executors" group'))
        else:
            self.stdout.write('Executors group already exists')

        # Get content types
        task_ct = ContentType.objects.get_for_model(Task)
        executor_ct = ContentType.objects.get_for_model(Executor)
        comment_ct = ContentType.objects.get_for_model(Comment)

        # Assign all permissions to Managers
        all_permissions = Permission.objects.filter(
            content_type__in=[task_ct, executor_ct, comment_ct]
        )
        managers_group.permissions.set(all_permissions)
        self.stdout.write(self.style.SUCCESS(f'Assigned {all_permissions.count()} permissions to Managers'))

        # Assign limited permissions to Executors
        executor_permissions = Permission.objects.filter(
            content_type=task_ct,
            codename__in=['view_task', 'change_task']
        ) | Permission.objects.filter(
            content_type=comment_ct,
            codename__in=['view_comment', 'add_comment', 'change_comment', 'delete_comment']
        ) | Permission.objects.filter(
            content_type=executor_ct,
            codename='view_executor'
        )
        executors_group.permissions.set(executor_permissions)
        self.stdout.write(self.style.SUCCESS(f'Assigned {executor_permissions.count()} permissions to Executors'))

        self.stdout.write(self.style.SUCCESS('\nPermission groups setup completed!'))
        self.stdout.write('\nGroup permissions summary:')
        self.stdout.write('- Managers: Full CRUD on Tasks, Executors, Comments')
        self.stdout.write('- Executors: View/Edit Tasks, Full Comments, View Executors')

