from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.models import *
# from django.db.models import Q
def insert_Dept(request):
    Dno=int(input("Enter the deptno: "))
    dname=input("Enter the dname: ")
    loc=input("Enter the Location: ")
    LDO=Dept.objects.get_or_create(deptno=Dno,deptname=dname,location=loc)
    if LDO[1]:
        LDO=Dept.objects.all()
        d={'LDO':LDO}
        return render (request,'display_dept.html',d)
    else:
        return HttpResponse("Dept is already presented")

def insert_Emp(request):
    emp_no=int(input("Enter the EmpNO: "))
    ename=input("Enter the Empname: ")
    job=input("Enter the job: ")
    mgr=input("Manager id: ")
    if mgr:
        MEO=Emp.objects.filter(empno=int(mgr))
    else:
        MEO=None
    hiredate=input("Enter the hiredate: ")
    salary=int(input("Enter the salary: "))
    comm=int(input("Enter the comm: "))
    if comm:
        comm=float(comm)
    else:
        comm=None
    deptno=Dept.objects.get(deptno=emp_no)
    EO=Emp.objects.get_or_create(empno=emp_no,empname=ename,job=job,mgr=mgr,hiredate=hiredate,salary=salary,comm=comm,deptno=deptno)
    if EO[1]:
        return HttpResponse("Employee is created")
    else:
        return HttpResponse("Employeed is presented")
    


def display_Emp(request):
        LEO=Emp.objects.all()
        d={'LEO':LEO}
        return render(request,'display_Emp.html',d)

def display_Dept(request):
    dept_data=Dept.objects.all()
    d={'dept_data':dept_data}
    return render(request,'display_Dept.html',d)




