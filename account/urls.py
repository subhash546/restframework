from rest_framework_simplejwt.views import TokenRefreshView
from .views import RegisterView,LoginView,TestProtectedView
from api import urls
from django.urls import path

urlpatterns=[
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/',RegisterView.as_view(),name="register"),
    path('login/',LoginView.as_view(),name="login"),  
    path('test/', TestProtectedView.as_view(), name='test'),  
    
]
