from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from . forms import RegisterForm

def signup(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('profile')
    
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Votre compte a été créé avec succès.")
            return redirect("profile")
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    
    return render(request, "registration/signup.html", {"form": form})

@login_required
def profile(request):
    """User profile view"""
    context = {
        'user': request.user,
    }
    return render(request, "registration/profile.html", context)

@login_required
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, "Vous avez été déconnecté.")
    return redirect("product_list")
