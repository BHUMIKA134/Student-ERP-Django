from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

from .forms import LoginForm

from students.models import Student

from teachers.models import Teacher

from results.models import Result

from attendance.models import Attendance




# Login View

def user_login(request):


    if request.method == "POST":


        form = LoginForm(request.POST)


        if form.is_valid():


            username = form.cleaned_data['username']

            password = form.cleaned_data['password']


            user = authenticate(

                username=username,

                password=password

            )


            if user:


                login(request,user)


                return redirect(
                    '/accounts/dashboard/'
                )


    else:

        form = LoginForm()



    return render(

        request,

        'accounts/login.html',

        {
            'form':form
        }

    )





# Logout View

def user_logout(request):

    logout(request)


    return redirect(

        '/accounts/login/'

    )




@login_required
def dashboard(request):


    # Student Count
    student_count = Student.objects.count()


    # Teacher Count
    teacher_count = Teacher.objects.count()


    # Result Count
    result_count = Result.objects.count()



    # Attendance Calculation

    total_attendance = Attendance.objects.count()


    present_count = Attendance.objects.filter(
        status="Present"
    ).count()



    absent_count = Attendance.objects.filter(
        status="Absent"
    ).count()



    if total_attendance > 0:

        attendance_percentage = round(
            (present_count / total_attendance) * 100
        )

    else:

        attendance_percentage = 0





    return render(

        request,

        'accounts/dashboard.html',

        {

            'student_count': student_count,

            'teacher_count': teacher_count,

            'result_count': result_count,

            'attendance_percentage': attendance_percentage,

            'present_count': present_count,

            'absent_count': absent_count

        }

    )