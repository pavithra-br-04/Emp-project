from django.shortcuts import render
from crm.models import Employeemodel #import models class
# Create your views here.
from django.views.generic import View

class CreateEmp(View):
    
    def get(self,request):
        
        return render(request,"add_employee.html")

    def post(self,request):
        
        print(request.POST)
        
        #we can use it here to create and modify the values 
        Employeemodel.objects.create(name= request.POST.get('username'),
                                     role=request.POST.get('userrole'),
                                     place=request.POST.get('userplace'),
                                     salary=request.POST.get('usersalary')
                                     )
        
        return render(request,"add_employee.html")
    
    #to list the added employee
class EmpView(View):
    def get(self,request):
        data=Employeemodel.objects.all()
        
        return render(request,'view_emp.html',{'data':data})
    
    #to update a value
    
class EmpUpdateView(View):
    
    def get(self,request,**kwargs): #kwargs return them as dictionary
        
        update_id=kwargs.get('pk') #value of pk is assigned to variable update_id
        
        emp_data = Employeemodel.objects.get(id=update_id)
        
        return render(request,'update_emp.html',{'emp_data':emp_data})
    
    # while updating they should be added in the same id 
    
    def post(self,request,**kwargs):
        
        update_id=kwargs.get('pk')
        
        emp_data=Employeemodel.objects.get(id=update_id) # 
        
        print(request.POST)
        
        emp_data.name=request.POST.get('username')
        emp_data.role=request.POST.get('userrole')
        emp_data.place=request.POST.get('userplace')
        emp_data.salary=request.POST.get('usersalary')
        emp_data.save()
        
        return render(request,'update_emp.html')
    
    #to delete a id
    
class EmpdeleteView(View):
    
    def get(self,request,**kwargs):
        
        delete_id=kwargs.get('pk')
        
        emp_data=Employeemodel.objects.get(id=delete_id)
        
        emp_data.delete()
        
        return render(request,'add_employee.html')
    
    #to get a data of a single person mentioned ny user
    
class EmpretrieveView(View):
    
    def get(self,request,**kwargs):
        
        emp_id=kwargs.get('pk')
        
        emp_data=Employeemodel.objects.get(id=emp_id)
        
        return render(request,'emp_details.html',{'emp_data':emp_data})  
        