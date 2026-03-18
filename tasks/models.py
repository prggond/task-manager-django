from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    due_date = models.DateField()

    class Meta:
        db_table = 'tasks'  # 👈 Laravel table name
        managed = False