from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
from account.models import User

# Register your models here.
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("email", "name", "city")


class UserModelAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    model = User
    list_display = ['id', 'email', 'name', 'is_active', 'is_staff', 'is_superuser', 'is_customer', 'is_seller']
    list_filter = ['is_superuser']
    fieldsets = [
        ('User Credentials', {'fields': ['email','password']}),
        ('Personal Informations', {'fields': ['name','city']}),
        ('Permissions', {'fields': ['is_active','is_staff','is_superuser','is_customer','is_seller']})
    ]

    # for css
    add_fieldsets = [
        (None, {'classes':['wide'],
                'fields': ['email', 'password1', 'password2'],})
    ]

    search_fields = ['email']
    ordering = ['email', 'id']
    filter_horizontal = []

# register the new UserModelAdmin
admin.site.register(User, UserModelAdmin)