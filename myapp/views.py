from django.shortcuts import render


# Pages

def listeSalaries(request):
    context = {}
    return render(request, "pages/listeSalaries.html", context)



# Functions

