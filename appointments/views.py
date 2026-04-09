from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from marketing import views
from .models import Appointment

#Create your views here.
@login_required
def appointment_list(request):
    appoinments = Appointment.objects.all()
    return render(request, 'app_list.html', {'appointments': appoinments})


# class AppointmentListView(views.View):
#     Appointments = Appointment.objects.all()
#     return render(request, 'app_list.html',
    
#     def post(self, request):
#         pass    