

from django.urls import path,include
from .views import getstudents,editstudent,EmployeeViewSet,BlogView,CommentView

from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('employee',EmployeeViewSet,basename="employee")

urlpatterns = [
    
    path('student/',getstudents,name="students"),
    path('student/<int:pk>/',editstudent,name="editstudent"),
    
    #EMployess
    #path('employee/',getEmployee.as_view(),name="employee"),
    #path('employee/<int:pk>/',singleEmployee.as_view(),name="employee"),
    
    path('blog/',BlogView.as_view()),
    path('comment/',CommentView.as_view()),
    
    path('',include(router.urls))
    
]