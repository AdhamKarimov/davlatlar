from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.Create_Davlat.as_view(), name='create'),
    path('index/', views.Bosh.as_view(), name='index'),
    path('delete<int:id>/', views.DeleteDavlat.as_view(), name='delete'),
    path('detail<int:id>/', views.DetailDavlat.as_view(), name='detail'),
    path('update<int:id>/', views.UpdateDavlat.as_view(), name='update'),
]