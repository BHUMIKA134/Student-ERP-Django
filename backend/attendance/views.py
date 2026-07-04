from django.shortcuts import render, redirect

from .models import Attendance

from .forms import AttendanceForm



# Attendance List + Filter

def attendance_list(request):

    status = request.GET.get('status')


    if status:

        attendance = Attendance.objects.filter(
            status=status
        )

    else:

        attendance = Attendance.objects.all()



    return render(

        request,

        'attendance/attendance_list.html',

        {
            'attendance': attendance
        }

    )



# Mark Attendance

def mark_attendance(request):


    if request.method == "POST":


        form = AttendanceForm(request.POST)


        if form.is_valid():

            form.save()

            return redirect(
                'attendance_list'
            )


    else:

        form = AttendanceForm()



    return render(

        request,

        'attendance/mark_attendance.html',

        {
            'form': form
        }

    )