from django.urls import path
from .views import ResgisterView
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView


urlpatterns = [
    path('register',ResgisterView.as_view(),name='resgister'),
    
    #this is given by drf itself
    path('login',TokenObtainPairView.as_view(),name='login'),
    path('token/refresh',TokenRefreshView.as_view(),name='refresh_token')
]

