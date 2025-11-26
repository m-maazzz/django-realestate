from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import CustomUser
from listings.models import Agent, Property


# Admin configuration for the CustomUser model
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """
    Admin interface for managing CustomUser model.
    Customizes the user interface with fields and permissions specific to the CustomUser.
    """
    # Displayed fields in the user list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'groups')

    # Grouping fields for the user detail view
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email')}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions', 'is_agent')}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )

    # Fields to display when adding a new user
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_staff', 'is_active')
        }),
    )

    # Search functionality for the user model
    search_fields = ('username', 'email')
    ordering = ('username',)


# Inline configuration to display properties within an agent's details
class PropertyInline(admin.TabularInline):
    """
    Inline configuration for displaying properties associated with an agent.
    """
    model = Property
    extra = 0  # No extra empty fields
    readonly_fields = ('title', 'price', 'listed_date')  # Display these fields as readonly


# Admin configuration for the Agent model
@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    """
    Admin interface for managing Agent model.
    Includes an inline list of properties associated with each agent.
    """
    list_display = ('name', 'email', 'phone', 'property_count')
    inlines = [PropertyInline]  # Display properties inline

    # Method to count the number of properties an agent has
    def property_count(self, obj):
        return obj.properties.count()

    property_count.short_description = 'Number of Properties'


# Registering Property model with Django admin
admin.site.register(Property)
