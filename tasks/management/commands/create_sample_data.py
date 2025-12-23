from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, User
from tasks.models import Task, Executor, Comment
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Create sample data for testing'

    def handle(self, *args, **options):
        # Ensure groups exist
        managers_group, _ = Group.objects.get_or_create(name='Managers')
        executors_group, _ = Group.objects.get_or_create(name='Executors')

        # Create admin user if not exists
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Created admin user (password: admin123)'))
        else:
            admin = User.objects.get(username='admin')
            self.stdout.write('Admin user already exists')

        # Create manager user
        if not User.objects.filter(username='manager').exists():
            manager = User.objects.create_user(
                username='manager',
                email='manager@example.com',
                password='manager123',
                first_name='John',
                last_name='Manager'
            )
            manager.groups.add(managers_group)
            self.stdout.write(self.style.SUCCESS('Created manager user (password: manager123)'))
        else:
            manager = User.objects.get(username='manager')
            self.stdout.write('Manager user already exists')

        # Create executor users
        executor_users = []
        for i, (first, last) in enumerate([('Alice', 'Developer'), ('Bob', 'Designer'), ('Charlie', 'Tester')], 1):
            username = first.lower()
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=f'{username}@example.com',
                    password=f'{username}123',
                    first_name=first,
                    last_name=last
                )
                user.groups.add(executors_group)
                executor_users.append(user)
                self.stdout.write(self.style.SUCCESS(f'Created executor user: {username} (password: {username}123)'))
            else:
                executor_users.append(User.objects.get(username=username))
                self.stdout.write(f'User {username} already exists')

        # Create Executor profiles
        departments = ['Development', 'Design', 'QA']
        for i, user in enumerate(executor_users):
            executor, created = Executor.objects.get_or_create(
                user=user,
                defaults={
                    'department': departments[i],
                    'phone': f'+1-555-000{i+1}'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created executor profile for {user.username}'))
            else:
                self.stdout.write(f'Executor profile for {user.username} already exists')

        # Create sample tasks
        executors = list(Executor.objects.all())
        task_data = [
            ('Implement user authentication', 'Add login and registration functionality', 'in_progress', 'high'),
            ('Design homepage layout', 'Create responsive homepage design', 'new', 'medium'),
            ('Write unit tests', 'Add tests for core functionality', 'new', 'low'),
            ('Fix navigation bug', 'Navigation menu not working on mobile', 'completed', 'high'),
            ('Update documentation', 'Add API documentation', 'cancelled', 'low'),
        ]

        for i, (title, desc, status, priority) in enumerate(task_data):
            task, created = Task.objects.get_or_create(
                title=title,
                defaults={
                    'description': desc,
                    'status': status,
                    'priority': priority,
                    'executor': executors[i % len(executors)] if executors else None,
                    'created_by': manager,
                    'due_date': date.today() + timedelta(days=i * 7)
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created task: {title}'))
                
                # Add sample comments
                Comment.objects.create(
                    task=task,
                    author=manager,
                    content=f'This task has been created and assigned.'
                )
                if executors:
                    Comment.objects.create(
                        task=task,
                        author=executors[i % len(executors)].user,
                        content='I will start working on this soon.'
                    )
            else:
                self.stdout.write(f'Task "{title}" already exists')

        self.stdout.write(self.style.SUCCESS('\nSample data creation completed!'))
        self.stdout.write('\nTest accounts:')
        self.stdout.write('- admin/admin123 (Superuser)')
        self.stdout.write('- manager/manager123 (Manager role)')
        self.stdout.write('- alice/alice123 (Executor role)')
        self.stdout.write('- bob/bob123 (Executor role)')
        self.stdout.write('- charlie/charlie123 (Executor role)')

