from django.urls import path
from .views import ResgisterView,UserProfileView
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView


urlpatterns = [
    path('register',ResgisterView.as_view(),name='resgister'),

    #this is given by drf itself
    path('login',TokenObtainPairView.as_view(),name='login'),
    path('token/refresh',TokenRefreshView.as_view(),name='refresh_token'),
    path('profile',UserProfileView.as_view(),name='get_profile')
]

