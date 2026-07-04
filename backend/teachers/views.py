from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect,get_object_or_404

from .models import Teacher

from .forms import TeacherForm



# Teacher List

def teacher_list(request):

    teachers = Teacher.objects.all()

    return render(
        request,
        'teachers/teacher_list.html',
        {
            'teachers':teachers
        }
    )



# Add Teacher

def add_teacher(request):

    if request.method == "POST":

        form = TeacherForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('teacher_list')


    else:

        form = TeacherForm()


    return render(
        request,
        'teachers/add_teacher.html',
        {
            'form':form
        }
    )



# Delete Teacher

def delete_teacher(request,id):

    teacher = get_object_or_404(
        Teacher,
        id=id
    )

    teacher.delete()


    return redirect(
        'teacher_list'
    )