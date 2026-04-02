from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render

from employees.models import Employees


# Create your views here.
def employee_details(request, pk):
    employee = get_object_or_404(Employees, pk=pk)
    context = {
        'employee': employee
    }
    return render(request, 'employee_details.html', context)