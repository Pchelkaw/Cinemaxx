from django.shortcuts import render, HttpResponseRedirect, redirect
from users.forms import UserLoginForm, UserRegisterForm
from django.contrib import messages
from django.contrib import auth
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

User = get_user_model()

# Create your views here.
@login_required(login_url='users:login')
def profile(request):
    if request.method == 'POST':
        user = request.user
        is_avatar_only = 'avatar' in request.FILES and 'full_name' not in request.POST and 'phone_number' not in request.POST
        
        # Update user fields
        if 'full_name' in request.POST:
            user.full_name = request.POST.get('full_name')
        if 'phone_number' in request.POST:
            user.phone_number = request.POST.get('phone_number')
        # Handle avatar upload
        if 'avatar' in request.FILES:
            user.avatar = request.FILES['avatar']
        user.save()
        
        # If it's only avatar upload, return JSON (no page reload)
        if is_avatar_only:
            return JsonResponse({'status': 'success', 'message': 'Avatar updated successfully!'})
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('users:profile')
    
    return render(request, 'users/profile.html')

def login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            try:
                user = User.objects.get(email=email)
                if user.check_password(password):
                    auth.login(request, user)
                    return redirect('movies:homepage')
                else:
                    form.add_error(None, 'Invalid email or password.')
            except User.DoesNotExist:
                form.add_error(None, 'Invalid email or password.')
    else:
        form = UserLoginForm()
    context = {'form': form}
    return render(request, 'users/login.html', context)

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('users:login'))
    else:
        form = UserRegisterForm()
    context = {'form': form}
    return render(request, 'users/register.html', context)

def logout(request):
    auth.logout(request)
    return redirect('movies:homepage')