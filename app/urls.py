from django.urls import path,include
from . import views
urlpatterns = [
    path("",views.EmpPage,name="emppage"),
    path("empinsert/",views.EmpInsert,name="empinsert"),
    path("empdata/",views.EmpdataPage,name="emp_data"),
    path("updatepage/<int:id>",views.EmpUpdateView,name="emp_up_page"),
    path("emp/update/<int:id>",views.EmpUpdate,name="emp_update"),
    path("emp/delete/<int:id>",views.EmpDelete,name="emp_delete"),
]
