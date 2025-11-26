from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import get_user_model
User = get_user_model()

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            # ✅ Check role and redirect accordingly
            if hasattr(user, 'is_agent') and user.is_agent:
                return redirect('agent_properties')
            else:
                return redirect('property_list_cbv')  # normal user
        else:
            messages.error(request, "Invalid credentials.")
    
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


from django.shortcuts import render
from listings.models import Property
from .decorators import agent_required

@agent_required
def agent_dashboard(request):
    properties = Property.objects.filter(agent__user=request.user)
    context = {'properties': properties}
    return render(request, 'agents/dashboard.html', context)


def is_superadmin(user):
    return user.is_superuser

@user_passes_test(is_superadmin)
def manage_agents(request):
    agents = User.objects.filter(is_agent=True)
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            User.objects.create_user(username=username, email=email, password=password, is_agent=True)
            messages.success(request, "Agent created successfully.")
            return redirect('manage_agents')

    return render(request, 'accounts/manage_agents.html', {'agents': agents})