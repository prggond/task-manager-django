from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from datetime import date
from .models import Task

def check_overdue(request):
    today = date.today()

    tasks = Task.objects.all()
    updated = 0

    for task in tasks:
        if task.due_date < today and task.status != "DONE":
            task.status = "OVERDUE"
            task.save()
            updated += 1

    return JsonResponse({
        "message": "Overdue check complete",
        "updated_tasks": updated
    })