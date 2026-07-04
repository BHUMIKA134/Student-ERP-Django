from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect

from .models import Result

from .forms import ResultForm



# Result List

def result_list(request):

    results = Result.objects.all()


    return render(

        request,

        'results/result_list.html',

        {
            'results':results
        }

    )



# Add Result

def add_result(request):


    if request.method == "POST":


        form = ResultForm(request.POST)


        if form.is_valid():

            form.save()


            return redirect(
                'result_list'
            )


    else:

        form = ResultForm()



    return render(

        request,

        'results/add_result.html',

        {
            'form':form
        }

    )