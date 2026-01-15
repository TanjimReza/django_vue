from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task


def index(request):
    """Landing page with links to both variants"""
    return render(request, 'home/index.html')


# =============================================================================
# VARIANT 1: Traditional Django Forms + Vue UI Enhancement
# Django handles: All CRUD via form POST (page reloads)
# Vue handles: Modal visibility, form validation, UI state
# =============================================================================

def variant1_list(request):
    """List all tasks - Django renders with {% for %} loop"""
    tasks = Task.objects.all()
    return render(request, 'home/variant1.html', {'tasks': tasks})


def variant1_create(request):
    """Create task via traditional form POST"""
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST.get('title', '').strip(),
            description=request.POST.get('description', '').strip(),
            priority=request.POST.get('priority', 'medium'),
            status=request.POST.get('status', 'pending'),
            due_date=request.POST.get('due_date') or None,
        )
        messages.success(request, 'Task created successfully!')
    return redirect('home:v1_list')


def variant1_update(request, task_id):
    """Update task via traditional form POST"""
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.title = request.POST.get('title', '').strip()
        task.description = request.POST.get('description', '').strip()
        task.priority = request.POST.get('priority', 'medium')
        task.status = request.POST.get('status', 'pending')
        task.due_date = request.POST.get('due_date') or None
        task.save()
        messages.success(request, 'Task updated successfully!')
    return redirect('home:v1_list')


def variant1_delete(request, task_id):
    """Delete task via form POST"""
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
    return redirect('home:v1_list')


# =============================================================================
# VARIANT 2: Server-Rendered + Vue Client-Side Reactivity
# Django handles: Render tasks as JSON, form processing
# Vue handles: Client-side filtering/sorting (NO fetch calls)
# =============================================================================

def variant2_list(request):
    """List tasks - Django passes normal context, template handles Vue data"""
    context = {
        'page_title': 'Task Manager',
        'tasks': Task.objects.all(),  # Normal queryset
        'priority_choices': Task.PRIORITY_CHOICES,  # Normal tuple
        'status_choices': Task.STATUS_CHOICES,  # Normal tuple
    }
    return render(request, 'home/variant2.html', context)


def variant2_create(request):
    """Create task via traditional form POST"""
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST.get('title', '').strip(),
            description=request.POST.get('description', '').strip(),
            priority=request.POST.get('priority', 'medium'),
            status=request.POST.get('status', 'pending'),
            due_date=request.POST.get('due_date') or None,
        )
        messages.success(request, 'Task created successfully!')
    return redirect('home:v2_list')


def variant2_update(request, task_id):
    """Update task via traditional form POST"""
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.title = request.POST.get('title', '').strip()
        task.description = request.POST.get('description', '').strip()
        task.priority = request.POST.get('priority', 'medium')
        task.status = request.POST.get('status', 'pending')
        task.due_date = request.POST.get('due_date') or None
        task.save()
        messages.success(request, 'Task updated successfully!')
    return redirect('home:v2_list')


def variant2_delete(request, task_id):
    """Delete task via form POST"""
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
    return redirect('home:v2_list')
