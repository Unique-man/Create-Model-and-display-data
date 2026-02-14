from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno=models.IntegerField(primary_key=True)
    deptname=models.CharField(max_length=20)
    location=models.CharField(max_length=20)
    def __str__(self):
        return self.deptname
class Emp(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20,unique=True)
    job=models.CharField(max_length=20,null=False)
    mgr=models.ForeignKey("self",on_delete=models.SET_NULL,null=True,blank=True)
    hiredate=models.DateField()
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    comm=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    deptno=models.ForeignKey(Dept,on_delete=models.CASCADE)
    def __str__(self):
        return self.empname