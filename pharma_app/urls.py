from django.urls import path
from . import views

urlpatterns = [
    path("login/",views.login_view,name="login"),
    path("logout/",views.logout_view,name="logout"),
    path("admin-homepage/",views.AdminHomePageView.as_view(),name="admin_homepage"),
    path("staff-homepage/",views.StaffHomePageView.as_view(),name="staff_homepage"),
    path("",views.PharmacistHomePageView.as_view(),name="pharmacist_homepage"),
    path("medicines/",views.MedicineListView.as_view(),name="medicine_list"),
    path("medicines/add/",views.MedicineCreateView.as_view(),name="medicine_create"),
    path("medicines/<int:pk>/edit/",views.MedicineUpdateView.as_view(),name="medicine_update"),
    path("medicines/<int:pk>/delete/",views.MedicineDelete.as_view(),name="medicine_delete")
  
]
