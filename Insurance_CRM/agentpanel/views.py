import re
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Client
from adminpanel.models import Campaign
from accounts.models import CustomUser
import json
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required



@login_required(login_url='loginpage')
def campaign_list(request):
    campaigns = Campaign.objects.filter(assigned_agents=request.user)
    return render(request, 'campaign_list.html', {'campaigns': campaigns})

@login_required(login_url='loginpage')
def add_client(request, id):
    try:
        campaign = Campaign.objects.get(id=id, assigned_agents=request.user)
    except Campaign.DoesNotExist:
        messages.error(request, 'Campaign not found')
        return redirect('campaign_list')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone_no = request.POST.get('phone_no', '').strip()
        aadhaar = request.POST.get('aadhaar', '').strip()
        pan = request.POST.get('pan', '').strip().upper()
        income = request.POST.get('income')
        childrens = request.POST.get('childrens')
        job = request.POST.get('job', '').strip()
        previous_insurance = request.POST.get('previous_insurance')
        address = request.POST.get('address', '').strip()

        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            messages.error(request, 'Enter a valid email address')
            return redirect('add_client', id=id)

        if Client.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('add_client', id=id)

        if not re.match(r'^\d{10}$', phone_no):
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('add_client', id=id)

        if Client.objects.filter(phone_no=phone_no).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('add_client', id=id)

        if not re.match(r'^\d{12}$', aadhaar):
            messages.error(request, 'Aadhaar number must be 12 digits')
            return redirect('add_client', id=id)

        if Client.objects.filter(aadhaar=aadhaar).exists():
            messages.error(request, 'Aadhaar already exists')
            return redirect('add_client', id=id)

        if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', pan):
            messages.error(request, 'Enter a valid PAN number')
            return redirect('add_client', id=id)

        if Client.objects.filter(pan=pan).exists():
            messages.error(request, 'PAN number already exists')
            return redirect('add_client', id=id)

        Client.objects.create(
            name=name,
            email=email,
            phone_no=phone_no,
            aadhaar=aadhaar,
            pan=pan,
            income=income,
            childrens=childrens,
            job=job,
            previous_insurance=previous_insurance,
            address=address,
            campaign=campaign,
            added_by=request.user
        )
        messages.success(request, 'Client added successfully')
        return redirect('campaign_list')

    return render(request, 'add_client.html', {'campaign': campaign})



def check_client_exists(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        field = data.get('field')
        value = data.get('value', '').strip()
        exists = False

        if field == 'email':
            exists = Client.objects.filter(email__iexact=value).exists()
        elif field == 'phone_no':
            exists = Client.objects.filter(phone_no=value).exists()
        elif field == 'aadhaar':
            exists = Client.objects.filter(aadhaar=value).exists()
        elif field == 'pan':
            exists = Client.objects.filter(pan__iexact=value).exists()

        return JsonResponse({'exists': exists})

    return JsonResponse({'exists': False})

@login_required(login_url='loginpage')
def profile(request):
    return render(request,'profile.html')



@login_required(login_url='loginpage')
def profile_update(request):
    user = request.user

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone_number', '').strip()
        image = request.FILES.get('profile_image')

        if CustomUser.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, 'This username already exists')
            return redirect('profile_update')

        if CustomUser.objects.exclude(id=user.id).filter(email=email).exists():
            messages.error(request, 'This email is already registered')
            return redirect('profile_update')

        if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', email):
            messages.error(request, 'Enter a valid Gmail address')
            return redirect('profile_update')

        if not re.match(r'^\d{10}$', phone):
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('profile_update')

        if CustomUser.objects.exclude(id=user.id).filter(Phone_no=phone).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('profile_update')

        user.first_name = first_name
        user.last_name = last_name
        user.username = username
        user.email = email
        user.Phone_no = phone

        if image:
            user.image = image

        user.save()
        messages.success(request, 'Profile updated successfully')
        return redirect('profile')

    return render(request, 'profile_update.html')




def check_profile_exists(request):
    field_type = request.GET.get('type')
    value = request.GET.get('value', '').strip()
    user_id = request.GET.get('user_id')
    exists = False

    if field_type == 'username':
        exists = CustomUser.objects.exclude(id=user_id).filter(username=value).exists()
    elif field_type == 'email':
        exists = CustomUser.objects.exclude(id=user_id).filter(email=value.lower()).exists()
    elif field_type == 'phone':
        exists = CustomUser.objects.exclude(id=user_id).filter(Phone_no=value).exists()

    return JsonResponse({'exists': exists})



@login_required(login_url='loginpage')
def client_list(request):
    clients = Client.objects.filter(added_by=request.user).order_by('-id')
    return render(request, 'client_list.html', {'clients': clients})


@login_required(login_url='loginpage')
def delete_client(request, id):
    client = get_object_or_404(Client, id=id, added_by=request.user)
    client.delete()
    messages.success(request, 'Client deleted successfully')
    return redirect('client_list')

@login_required(login_url='loginpage')
def edit_client(request, id):
    client = get_object_or_404(Client, id=id, added_by=request.user)
    campaigns = Campaign.objects.filter(assigned_agents=request.user)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone_no = request.POST.get('phone_no', '').strip()
        aadhaar = request.POST.get('aadhaar', '').strip()
        pan = request.POST.get('pan', '').strip().upper()
        income = request.POST.get('income')
        childrens = request.POST.get('childrens')
        job = request.POST.get('job', '').strip()
        previous_insurance = request.POST.get('previous_insurance')
        address = request.POST.get('address', '').strip()
        campaign_id = request.POST.get('campaign')

        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            messages.error(request, 'Enter a valid email address')
            return redirect('edit_client', id=id)

        if Client.objects.exclude(id=client.id).filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_client', id=id)

        if not re.match(r'^\d{10}$', phone_no):
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_client', id=id)

        if Client.objects.exclude(id=client.id).filter(phone_no=phone_no).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('edit_client', id=id)

        if not re.match(r'^\d{12}$', aadhaar):
            messages.error(request, 'Aadhaar number must be 12 digits')
            return redirect('edit_client', id=id)

        if Client.objects.exclude(id=client.id).filter(aadhaar=aadhaar).exists():
            messages.error(request, 'Aadhaar already exists')
            return redirect('edit_client', id=id)

        if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', pan):
            messages.error(request, 'Enter a valid PAN number')
            return redirect('edit_client', id=id)

        if Client.objects.exclude(id=client.id).filter(pan=pan).exists():
            messages.error(request, 'PAN number already exists')
            return redirect('edit_client', id=id)

        campaign = get_object_or_404(
            Campaign,
            id=campaign_id,
            assigned_agents=request.user
        )

        client.name = name
        client.email = email
        client.phone_no = phone_no
        client.aadhaar = aadhaar
        client.pan = pan
        client.income = income
        client.childrens = childrens
        client.job = job
        client.previous_insurance = previous_insurance
        client.address = address
        client.campaign = campaign
        client.save()

        messages.success(request, 'Client updated successfully')
        return redirect('client_list')

    return render(request, 'edit_client.html', {
        'client': client,
        'campaigns': campaigns
    })




def check_client_edit_exists(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        field = data.get('field')
        value = data.get('value', '').strip()
        client_id = data.get('client_id')
        exists = False

        if field == 'email':
            exists = Client.objects.filter(email__iexact=value).exclude(id=client_id).exists()
        elif field == 'phone_no':
            exists = Client.objects.filter(phone_no=value).exclude(id=client_id).exists()
        elif field == 'aadhaar':
            exists = Client.objects.filter(aadhaar=value).exclude(id=client_id).exists()
        elif field == 'pan':
            exists = Client.objects.filter(pan__iexact=value).exclude(id=client_id).exists()

        return JsonResponse({'exists': exists})

    return JsonResponse({'exists': False})



@login_required(login_url='loginpage')
def reset_password(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password', '').strip()
        new_password = request.POST.get('new_password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        user = request.user

        if not user.check_password(current_password):
            messages.error(request, 'Current password is incorrect')
            return redirect('reset_password')

        if len(new_password) < 8:
            messages.error(request, 'Password must contain minimum 8 characters')
            return redirect('reset_password')

        if not re.search(r'[a-z]', new_password):
            messages.error(request, 'Password must contain at least one small letter')
            return redirect('reset_password')

        if not re.search(r'[A-Z]', new_password):
            messages.error(request, 'Password must contain at least one capital letter')
            return redirect('reset_password')

        if not re.search(r'[0-9]', new_password):
            messages.error(request, 'Password must contain at least one number')
            return redirect('reset_password')

        if new_password != confirm_password:
            messages.error(request, 'Confirm password does not match')
            return redirect('reset_password')

        if current_password == new_password:
            messages.error(request, 'New password cannot be same as current password')
            return redirect('reset_password')

        user.set_password(new_password)
        user.save()
        

        messages.success(request, 'Password updated successfully')
        return redirect('loginpage')

    return render(request, 'reset_password.html')