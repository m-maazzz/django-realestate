from django.contrib import admin
from .models import Agent, Property, PropertyImage, Inquiry

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

# @admin.register(Property)
# class PropertyAdmin(admin.ModelAdmin):
#     list_display = ('title', 'price', 'location', 'bedrooms', 'bathrooms', 'is_featured')
#     list_filter = ('is_featured', 'location')
#     search_fields = ('title', 'location')
#     inlines = [PropertyImageInline]

# @admin.register(Agent)
# class AgentAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'phone')

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'property', 'created_at')
