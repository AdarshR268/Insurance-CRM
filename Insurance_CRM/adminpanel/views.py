
from django.shortcuts import render, redirect,get_object_or_404
from .models import *
from accounts.models import CustomUser
from django.http import JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import auth
import random, re,os
from datetime import date
from django.utils import timezone
from datetime import datetime
from agentpanel.models import Client
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


# Create your views here.
def homepage(request):
    return render(request, 'homepage.html')

@login_required(login_url='loginpage')
def add_agent(request):

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        user_name = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone_number', '').strip()
        image = request.FILES.get('profile_image')

        if CustomUser.objects.filter(username=user_name).exists():
            messages.error(request,'This username already exists')
            return redirect('add_agent')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request,'This email is already registered')
            return redirect('add_agent')
        if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$',email):
            messages.error(request,'Enter a valid Gmail address')
            return redirect('add_agent')
        if not re.match(r'^\d{10}$', phone):
            messages.error(request,'Phone number must be exactly 10 digits')
            return redirect('add_agent')
        if CustomUser.objects.filter(Phone_no=phone).exists():
            messages.error(request,'Phone number already exists')
            return redirect('add_agent')
        password = str(random.randint(100000, 999999))
        user = CustomUser.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=user_name,
            email=email,
            Phone_no=phone,
            image=image,
            password=password
        )
        subject = 'Insurance CRM Login Credentials'
        message = (
            f"Hello {first_name},\n\n"
            f"Your account has been created successfully.\n\n"
            f"Username : {user.username}\n"
            f"Password : {password}\n"
            f"Email : {user.email}\n\n"
        )
        try:
            send_mail(subject,message,settings.EMAIL_HOST_USER,[user.email],fail_silently=False)
            messages.success(request,'Agent added successfully and credentials sent to email')
        except Exception as e:
            messages.warning(request,f'Agent created but email sending failed: {e}')
        return redirect('add_agent')
    return render(request,'add_agent.html')

@login_required(login_url='loginpage')
def adminhome(request):
    return render(request, 'adminhome.html')

@login_required(login_url='loginpage')
def agenthome(request):
    return render(request, 'agenthome.html')


@login_required(login_url='loginpage')
def view_agents(request):
    agents = CustomUser.objects.filter(is_staff = '0')
    return render(request,'view_agents.html',{'agents': agents})


@login_required(login_url='loginpage')
def edit_agent(request, id):
    agent = get_object_or_404(CustomUser, id=id)
    
    if request.method == 'POST':
        
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone_number', '').strip()
        
        
        if CustomUser.objects.filter(username=username).exclude(id=agent.id).exists():
            messages.error(request, 'This username already exists')
            return redirect('edit_agent', id=agent.id)
            
        if CustomUser.objects.filter(email=email).exclude(id=agent.id).exists():
            messages.error(request, 'This email is already registered')
            return redirect('edit_agent', id=agent.id)
            
        if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', email):
            messages.error(request, 'Enter a valid Gmail address')
            return redirect('edit_agent', id=agent.id)
            
        if not re.match(r'^\d{10}$', phone):
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_agent', id=agent.id)
            
        if CustomUser.objects.filter(Phone_no=phone).exclude(id=agent.id).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('edit_agent', id=agent.id)

    
        agent.first_name = first_name
        agent.last_name = last_name
        agent.username = username
        agent.email = email
        agent.Phone_no = phone

    
        if request.FILES.get('profile_image'):
           
            if agent.image and os.path.isfile(agent.image.path):
                os.remove(agent.image.path)
           
            agent.image = request.FILES.get('profile_image')

       
        agent.save()
        messages.success(request, "Agent updated successfully!")
        return redirect('view_agents')

    return render(request, 'edit_agent.html', {'agent': agent})



@login_required(login_url='loginpage')
def delete_agent(request, id):
    agent = get_object_or_404(CustomUser,id=id)
    agent.delete()
    messages.success(request,'Agent deleted successfully')
    return redirect('view_agents')


@login_required(login_url='loginpage')
def add_campaign(request):
    agents = CustomUser.objects.filter(is_staff='0')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        place = request.POST.get('place', '').strip()
        date = request.POST.get('date', '').strip()
        time = request.POST.get('time', '').strip()
        image = request.FILES.get('campaign_image')
        assigned_agent_ids = request.POST.getlist('assigned_agents')
        
        if not name or not place or not date or not time:
            messages.error(request, "All fields except image are required.")
            return render(request, 'add_campaign.html', {'agents': agents})

        try:
            input_datetime_str = f"{date} {time}"
            
            if len(time.split(':')) == 3:
                naive_datetime = datetime.strptime(input_datetime_str, "%Y-%m-%d %H:%M:%S")
            else:
                naive_datetime = datetime.strptime(input_datetime_str, "%Y-%m-%d %H:%M")
            
            campaign_datetime = timezone.make_aware(naive_datetime, timezone.get_current_timezone())

            if campaign_datetime <= timezone.now():
                messages.error(request, "The campaign date and time must be in the future.")
                return render(request, 'add_campaign.html', {'agents': agents})
                
        except ValueError:
            messages.error(request, "Invalid date or time format.")
            return render(request, 'add_campaign.html', {'agents': agents})

        if Campaign.objects.filter(name__iexact=name).exists():
            messages.error(request, f"A campaign named '{name}' already exists.")
            return render(request, 'add_campaign.html', {'agents': agents})

        try:
            campaign = Campaign.objects.create(
                name=name,
                place=place,
                date=date,
                time=time,
                image=image
            )

            if assigned_agent_ids:
                campaign.assigned_agents.set(assigned_agent_ids)

            messages.success(request, "Campaign added successfully!")
            return redirect('add_campaign') 
        except Exception as e:
            messages.error(request, f"An error occurred while creating the campaign: {e}")
            return render(request, 'add_campaign.html', {'agents': agents})

    return render(request, 'add_campaign.html', {'agents': agents})





def check_campaign_name(request):
    name = request.GET.get('name', '').strip()
    exists = Campaign.objects.filter(name__iexact=name).exists()
    return JsonResponse({'exists': exists})




@login_required(login_url='loginpage')
def view_campaigns(request):
    campaigns = Campaign.objects.all().order_by('-created_at')
    return render(request, 'view_campaigns.html', {'campaigns': campaigns})


@login_required(login_url='loginpage')
def edit_campaign(request, id):
    campaign = get_object_or_404(Campaign, id=id)
    agents = CustomUser.objects.filter(is_staff='0')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        place = request.POST.get('place', '').strip()
        date = request.POST.get('date', '').strip()
        time = request.POST.get('time', '').strip()
        assigned_agent_ids = request.POST.getlist('assigned_agents')

        
        if Campaign.objects.filter(name__iexact=name).exclude(id=campaign.id).exists():
            messages.error(request, f"Another campaign named '{name}' already exists.")
            return render(request, 'edit_campaign.html', {'campaign': campaign, 'agents': agents})

        
        campaign.name = name
        campaign.place = place
        campaign.date = date
        campaign.time = time

       
        if request.FILES.get('campaign_image'):
            if campaign.image and os.path.isfile(campaign.image.path):
                try:
                    os.remove(campaign.image.path)
                except Exception:
                    pass
            campaign.image = request.FILES.get('campaign_image')

        campaign.save()
        
        
        campaign.assigned_agents.set(assigned_agent_ids)

        messages.success(request, "Campaign updated successfully!")
        return redirect('view_campaigns')

    return render(request, 'edit_campaign.html', {'campaign': campaign, 'agents': agents})


@login_required(login_url='loginpage')
def delete_campaign(request, id):
    if request.method == 'POST':
        campaign = get_object_or_404(Campaign, id=id)
        
        
        if campaign.image and os.path.isfile(campaign.image.path):
            try:
                os.remove(campaign.image.path)
            except Exception:
                pass
                
        campaign.delete()
        messages.success(request, "Campaign was successfully removed.")
    return redirect('view_campaigns')


@login_required(login_url='loginpage')
def all_clients(request):
    clients = Client.objects.all().order_by('-id')
    return render(request, 'all_clients.html', {'clients': clients})


@login_required(login_url='loginpage')
def agent_clients(request, id):
    agent = get_object_or_404(CustomUser, id=id)
    clients = Client.objects.filter(added_by=agent).order_by('-id')
    
    context = {
        'agent': agent,
        'clients': clients
    }
    return render(request, 'agent_clients.html', context)



@login_required(login_url='loginpage')
def campaign_clients(request, id):
    campaign = get_object_or_404(Campaign, id=id)
    clients = Client.objects.filter(campaign=campaign).select_related('added_by', 'campaign').order_by('-id')
    
    context = {
        'campaign': campaign,
        'clients': clients
    }
    return render(request, 'campaign_clients.html', context)





def check_username(request):
    username = request.GET.get('username', '').strip()
    exists = CustomUser.objects.filter(username=username).exists()
    return JsonResponse({'exists': exists})

def check_email(request):
    email = request.GET.get('email', '').strip().lower()
    exists = CustomUser.objects.filter(email=email).exists()
    return JsonResponse({'exists': exists})

def check_phone(request):
    phone = request.GET.get('phone', '').strip()
    exists = CustomUser.objects.filter(Phone_no=phone).exists()
    return JsonResponse({'exists': exists})

