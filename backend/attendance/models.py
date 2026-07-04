from django.db import models

# Create your models here.
from django.db import models

from students.models import Student



class Attendance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField(
        auto_now_add=True
    )

    subject = models.CharField(
        max_length=100
    )


    STATUS_CHOICES = [

        ('Present','Present'),

        ('Absent','Absent'),

    ]


    status = models.CharField(

        max_length=10,

        choices=STATUS_CHOICES

    )


    def __str__(self):

        return self.student.name