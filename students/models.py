
import os
import uuid
from django.db import models

def student_photo_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('student_photos', filename)

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=1)
    student_id = models.CharField(max_length=20, unique=True)
    photo = models.ImageField(upload_to=student_photo_path)

    def __str__(self):
        return self.name
