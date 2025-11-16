from . import views
from django.urls import path


urlpatterns = [
    # path('',views.EmployeeView.as_view(),name='employee'),
    path('students/',views.StudentView.as_view(),name='students'),
    path('students/<int:pk>/',views.StudentView.as_view(),name='students_detail'),
]
