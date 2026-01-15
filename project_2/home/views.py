from django.shortcuts import redirect, render
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import Task


def index(request):
    return render(request, "home/index.html")


def _serialize_task(task):
    return {
        "id": task.id,
        "title": task.title,
        "is_done": task.is_done,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }


def _handle_task_action(request):
    action = request.POST.get("action")

    if action == "create":
        title = request.POST.get("title", "").strip()
        if title:
            Task.objects.create(title=title)
        return

    if action not in {"toggle", "edit", "delete"}:
        return

    task_id = request.POST.get("task_id")
    if not task_id:
        return

    task = Task.objects.filter(pk=task_id).first()
    if not task:
        return

    if action == "delete":
        task.delete()
        return

    if action == "toggle":
        is_done_value = request.POST.get("is_done")
        if is_done_value in {"true", "false"}:
            task.is_done = is_done_value == "true"
        else:
            task.is_done = not task.is_done

    if action == "edit":
        title = request.POST.get("title", "").strip()
        if not title:
            return
        task.title = title

    task.save()


def _build_context(message):
    tasks = list(Task.objects.order_by("-created_at"))
    return {
        "tasks_json": [_serialize_task(task) for task in tasks],
        "task_count": len(tasks),
        "welcome_message": message,
    }


@ensure_csrf_cookie
def inline_demo(request):
    if request.method == "POST":
        _handle_task_action(request)
        return redirect("home:inline_demo")

    context = _build_context("Django rendered this page and sent initial task data.")
    return render(request, "home/inline.html", context)


@ensure_csrf_cookie
def separate_demo(request):
    if request.method == "POST":
        _handle_task_action(request)
        return redirect("home:separate_demo")

    context = _build_context("Django rendered this page and sent initial task data.")
    return render(request, "home/separate.html", context)
