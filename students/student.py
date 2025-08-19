from django.db import models
import uuid

class Student(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False)
    roll_no = models.CharField(max_length=20, primary_key=True)
    name = models.TextField()
    branch = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
