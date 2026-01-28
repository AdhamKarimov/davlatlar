from django.urls import path
from . import views

urlpatterns = [
    path('',views.BoshSahifa.as_view(),name='boshsahifa'),
    path('register/',views.RegisterView.as_view(),name='register'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('verify/',views.VerifyView.as_view(),name='verify'),
    path('logout/',views.logout_out,name='logout'),

]