from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import auth
from django.contrib import messages



def loginpage(request):
    return render(request, 'loginpage.html')

def login_fun(request):
    if request.method == 'POST':  
        username = request.POST['username']
        password = request.POST['password']        
        user = auth.authenticate(username=username, password=password)       
        if user is not None:
            if user.is_authenticated:  
                if user.is_staff:
                    login(request, user)
                    request.session['user'] = user.username  
                    return redirect('adminhome')
                else:
                    login(request, user)
                    request.session['user'] = user.username  
                    
                    return redirect('agenthome')            
        else:
            messages.info(request, 'Invalid Username or Password')
            return redirect('loginpage')
    return render(request, 'loginpage.html')


def logout_fun(request):
    auth.logout(request)
    return redirect('loginpage')