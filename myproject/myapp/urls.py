
from django.urls import path
from .views import *
urlpatterns = [
    
    path('',home,name='home'),
    path('registation/',registation,name='registation'),
    path('login_view/',login_view,name='login_view'),
    path('logout_view/',logout_view,name='logout_view'),
    path('changePassword/',changePassword,name='changePassword'),
    path('profile/',profile,name='profile'),
    
    # job
    path('jobDetiels/',jobDetiels,name='jobDetiels'),
    path('jobAdd/',jobAdd,name='jobAdd'),
    path('myjobDelete/<int:id>/',myjobDelete,name='myjobDelete'),
    
]
