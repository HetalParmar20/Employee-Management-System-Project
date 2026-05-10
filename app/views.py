from django.shortcuts import render,redirect
from django.contrib import messages
from  .models import *
# Create your views here.
def EmpPage(request):
    return render(request,"app/emp_insert.html")

def EmpInsert(request):
    if request.method == "POST":
        empname = request.POST.get('empname')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        address = request.POST.get('add')
        department = request.POST.get('dept')
        salary = request.POST.get('salary')
        photo = request.FILES.get('photo')

        Employee.objects.create(
            empname=empname,
            gender=gender,
            dob=dob,
            email=email,
            contact=contact,
            address=address,
            department=department,
            salary=salary,
            photo=photo
        )
        messages.success(request, "Employee added successfully!")
        return redirect('emp_data')
    return render(request, 'app/emp_insert.html')

def EmpdataPage(request):
    emp = Employee.objects.all()
    return render(request,"app/emp_data.html",{'emp':emp})

def EmpUpdateView(request,id):
    get_data = Employee.objects.get(pk=id)
    return render(request,"app/emp_update.html",{'key2':get_data})

def EmpUpdate(request,id):
    emp = Employee.objects.get(id=id)

    if request.method == "POST":
        emp.empname = request.POST.get('empname')
        emp.gender = request.POST.get('gender')
        emp.dob = request.POST.get('dob')
        emp.email = request.POST.get('email')
        emp.contact = request.POST.get('contact')
        emp.address = request.POST.get('add')
        emp.department = request.POST.get('dept')
        emp.salary = request.POST.get('salary')

        if request.FILES.get('photo'):
            emp.photo = request.FILES.get('photo')

        emp.save()
        return redirect('emp_data')

    return render(request,"app/emp_update.html",{'emp':emp})

def EmpDelete(request,id):
    emp = Employee.objects.get(id=id)
    if request.method == 'POST':
        emp.delete()
        return redirect('emp_data')
    return render(request,"app/emp_data.html",{'emp':emp})