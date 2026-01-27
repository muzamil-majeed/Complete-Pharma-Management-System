from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import LoginForm,MedicineModelForm
from .models import MedicineModel
from collections import defaultdict
from django.core.exceptions import PermissionDenied

# Create your views here.


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")
        user = authenticate(request,username=username, password=password)

        if user:
            login(request,user)
           

            if user.role == "admin":
                return redirect("admin_homepage")
            
            elif user.role == "staff":
                return redirect("staff_homepage")
            elif user.role == "pharmacist":
                return redirect("pharmacist_homepage")
            else:
                messages.error(request, "Role not recognized. Contact admin.")
                return redirect("login")
        else:
            messages.error(request,"Invalid details Please check them")
    return render(request,"pharma_app/login.html",{"form":form})

def logout_view(request):
    logout(request)
    return redirect("login")


class AdminHomePageView(LoginRequiredMixin,View):
    login_url = 'login' 
    def get(self,request):
        return render(request,"pharma_app/admin_home_page.html")
    

class StaffHomePageView(LoginRequiredMixin,View):
    login_url = 'login'

    def get(self,request):
        if request.user.role != "admin":
            raise PermissionDenied()
        return render(request,"pharma_app/staff_home_page.html")
    

class PharmacistHomePageView(LoginRequiredMixin,View):
    login_url = 'login'

    def get(self,request):
        return render(request,"pharma_app/pharmacist_home_page.html")
    


class MedicineListView(LoginRequiredMixin,View):
    def get(self,request):
        if request.user.role not in ["admin", "pharmacist"]:
            raise PermissionDenied()
        medicines = MedicineModel.objects.all()
        medicines_by_company = defaultdict(list) #for every key, value is list
        for medicine in medicines:
            medicines_by_company[medicine.company].append(medicine)
        medicines_by_company_list = list(medicines_by_company.items())
        return render(request,"pharma_app/medicine_list.html",{"medicines_by_company":medicines_by_company_list})

class MedicineCreateView(LoginRequiredMixin,View):
    def get(self,request):
        if request.user.role not in ["admin", "pharmacist"]:
            raise PermissionDenied()
        form = MedicineModelForm()
        return render(request,"pharma_app/medicine_form.html",{"form":form})
    def post(self,request):
        if request.user.role not in ["admin", "pharmacist"]:
            raise PermissionDenied()
        form = MedicineModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("medicine_list")
        return render(request,"pharma_app/medicine_form.html",{"form":form})


class MedicineUpdateView(LoginRequiredMixin,View):
    def get(self,request,pk):
        if request.user.role not in ["admin", "pharmacist"]:
            raise PermissionDenied()
        try:
            medicine = MedicineModel.objects.get(pk=pk)
        except MedicineModel.DoesNotExist:
            return redirect("medicine_list")
        form = MedicineModelForm(instance=medicine)
        return render(request,"pharma_app/medicine_form.html",{"form":form})

    def post(self,request,pk):
        if request.user.role not in ["admin", "pharmacist"]:
            raise PermissionDenied()
        try:
            medicine = MedicineModel.objects,get(pk=pk)
        except MedicineModel.DoesNotExist:
            return redirect("medicine_list")
        form = MedicineModelForm(request.POST,instance=medicine)
        if form.is_valid():
            form.save()
            return redirect("medicine_list")
        return render(request,"pharma_app/medicine_form.html",{"form":form})

        

class MedicineDelete(LoginRequiredMixin,View):
    def get(self,request,pk):
        if request.user.role != "admin":
            raise PermissionDenied()
    
        medicine = MedicineModel.objects.get(pk=pk)
        medicine.delete()
        return redirect("medicine_list")