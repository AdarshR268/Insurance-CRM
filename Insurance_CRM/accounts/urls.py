from django.urls import path
from . import views


urlpatterns = [
    path('',views.loginpage,name='loginpage'),
    path('logout_fun',views.logout_fun,name='logout_fun'),
    path('login_fun',views.login_fun,name='login_fun'),


]