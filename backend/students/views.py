from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Student
from .forms import StudentForm



# Student List + Search

def student_list(request):

    search = request.GET.get('search')


    if search:

        students = Student.objects.filter(

            Q(name__icontains=search) |
            Q(email__icontains=search) |
            Q(course__icontains=search)

        )

    else:

        students = Student.objects.all()



    return render(

        request,

        'students/student_list.html',

        {
            'students': students
        }

    )



# Add Student

def add_student(request):

    if request.method == "POST":

        form = StudentForm(

            request.POST,

            request.FILES

        )


        if form.is_valid():

            form.save()

            return redirect(
                'student_list'
            )


    else:

        form = StudentForm()



    return render(

        request,

        'students/add_student.html',

        {
            'form':form
        }

    )



# Delete Student

def delete_student(request,id):

    student = get_object_or_404(

        Student,

        id=id

    )


    student.delete()


    return redirect(

        'student_list'

    )



# Student Profile

def student_profile(request,id):

    student = get_object_or_404(

        Student,

        id=id

    )


    return render(

        request,

        'students/student_profile.html',

        {
            'student':student
        }

    )