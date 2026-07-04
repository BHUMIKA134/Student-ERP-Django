from django.db import models

# Create your models here.
from django.db import models

from students.models import Student



class Result(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )


    subject = models.CharField(
        max_length=100
    )


    marks = models.IntegerField()


    semester = models.IntegerField()



    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def grade(self):

        if self.marks >= 90:
            return "A+"

        elif self.marks >= 80:
            return "A"

        elif self.marks >= 70:
            return "B"

        elif self.marks >= 60:
            return "C"

        elif self.marks >= 50:
            return "D"

        else:
            return "F"



    def __str__(self):

        return self.student.name