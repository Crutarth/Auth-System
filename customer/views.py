from django.shortcuts import render, redirect
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.contrib.auth import logout
# from django.contrib.auth.decorators import login_required
from core.decorators import login_and_role_reqired

# Create your views here.

# @login_required
@login_and_role_reqired('customer')
def customer_dashboard_view(request):
    return render(request, 'customer/dashboard.html')

# @login_required
@login_and_role_reqired('customer')
def customer_password_change_view(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            logout(request)
            messages.success(request, "Password changed successfully. Please login with new password.")
            return redirect('login')
        else:
            # Handle the form errors and diaplay them to user
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'customer/password_change.html')