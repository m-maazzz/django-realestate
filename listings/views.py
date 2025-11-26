from django.views.generic import ListView, DetailView
from .models import Property
from django.shortcuts import render, get_object_or_404, redirect
from .models import Property, Inquiry,Favorite, PropertyImage
from .forms import InquiryForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.forms import modelform_factory


# class PropertyListView(ListView):
#     model = Property
#     template_name = 'listings/property_list.html'
#     context_object_name = 'properties'

# class PropertyDetailView(DetailView):
#     model = Property
#     template_name = 'listings/property_detail.html'
#     context_object_name = 'property'


# def property_list(request):
#     properties = Property.objects.all()
#     return render(request, 'listings/property_list.html', {'properties': properties})

# def property_detail(request, pk):
#     property = get_object_or_404(Property, pk=pk)
#     return render(request, 'listings/property_detail.html', {'property': property})



def property_detail(request, pk):
    # Get the property object and related images
    property_obj = get_object_or_404(Property, pk=pk)
    images = property_obj.images.all()

    # Handle inquiry form submission
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.property = property_obj
            if request.user.is_authenticated:
                inquiry.user = request.user
            inquiry.save()
            messages.success(request, "Your inquiry has been sent successfully!")
            return redirect('property_detail', pk=property_obj.pk)  # Redirect to avoid resubmitting the form
    else:
        # If GET request, initialize an empty form
        form = InquiryForm()

    # Handle favorites - get favorite properties for the logged-in user
    favorite_ids = []
    if request.user.is_authenticated:
        # Retrieve the IDs of properties favorited by the user
        favorite_ids = Favorite.objects.filter(user=request.user).values_list('property_id', flat=True)

    # Context to be passed to the template
    context = {
        'property': property_obj,
        'images': images,
        'form': form,
        'favorite_ids': favorite_ids,  # Pass the list of favorite property IDs
    }

    # Render the property detail page
    return render(request, 'listings/property_detail.html', context)
@login_required
def inquiry_dashboard(request):
    if hasattr(request.user, 'agent_profile'):
        agent = request.user.agent_profile
        inquiries = Inquiry.objects.filter(property__agent=agent).select_related('property').order_by('-created_at')
    else:
        inquiries = Inquiry.objects.none()  # no inquiries for non-agents
    return render(request, 'listings/inquiry_dashboard.html', {'inquiries': inquiries})


from django.db.models import Q
from django.core.paginator import Paginator

def property_list(request):
    query = request.GET.get('q')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    properties = Property.objects.all()

    # Apply filters
    if query:
        properties = properties.filter(Q(title__icontains=query))
    if min_price:
        try:
            min_price = float(min_price)
            properties = properties.filter(price__gte=min_price)
        except ValueError:
            pass
    if max_price:
        try:
            max_price = float(max_price)
            properties = properties.filter(price__lte=max_price)
        except ValueError:
            pass

    # Pagination
    paginator = Paginator(properties, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Determine favorites for logged-in users
   
    context = {
        'page_obj': page_obj,
        'properties': properties,
        # pass list of favorited property IDs
    }
    return render(request, 'listings/property_list.html', context)

@login_required
def toggle_favorite(request, property_id):
    property = Property.objects.get(id=property_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, property=property)
    if not created:
        favorite.delete()
    return redirect('property_detail_cbv', pk=property_id)

@login_required
def my_favorites(request):
    # Get all favorite property IDs for this user
    favorite_properties = Property.objects.filter(favorite__user=request.user)

    context = {
        'favorite_properties': favorite_properties
    }
    return render(request, 'listings/my_favorites.html', context)



@login_required
def agent_properties(request):
    """List all properties of the logged-in agent"""
    if not hasattr(request.user, 'agent_profile'):
        messages.error(request, "You are not authorized to view this page.")
        return redirect('login')
    agent = request.user.agent_profile
    properties = Property.objects.filter(agent=agent).order_by('-listed_date')
    return render(request, 'listings/agent_properties.html', {'properties': properties})


@login_required
def add_property(request):
    """Allow agents to add new properties with images"""
    if not hasattr(request.user, 'agent_profile'):
        messages.error(request, "You are not authorized to add properties.")
        return redirect('login')

    PropertyForm = modelform_factory(Property, exclude=['agent', 'listed_date'])
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        files = request.FILES.getlist('images')
        if form.is_valid():
            prop = form.save(commit=False)
            prop.agent = request.user.agent_profile
            prop.save()

            # Save multiple images
            for f in files:
                PropertyImage.objects.create(property=prop, image=f)

            messages.success(request, "Property added successfully with images!")
            return redirect('agent_properties')
    else:
        form = PropertyForm()

    return render(request, 'listings/add_property.html', {'form': form})

@login_required
def edit_property(request, pk):
    """Edit an existing property (only if it belongs to the agent)"""
    prop = get_object_or_404(Property, pk=pk, agent=request.user.agent_profile)
    PropertyForm = modelform_factory(Property, exclude=['agent', 'listed_date'])
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=prop)
        files = request.FILES.getlist('images')
        if form.is_valid():
            form.save()
            for f in files:
                PropertyImage.objects.create(property=prop, image=f)
            messages.success(request, "Property updated successfully!")
            return redirect('agent_properties')
    else:
        form = PropertyForm(instance=prop)
    images = prop.images.all()
    return render(request, 'listings/edit_property.html', {'form': form, 'images': images})

@login_required
def delete_property(request, pk):
    """Delete a property owned by the agent"""
    prop = get_object_or_404(Property, pk=pk, agent=request.user.agent_profile)
    prop.delete()
    messages.success(request, "Property deleted successfully!")
    return redirect('agent_properties')

@login_required
def delete_property_image(request, image_id):
    image = get_object_or_404(PropertyImage, id=image_id, property__agent=request.user.agent_profile)
    image.delete()
    messages.success(request, "Image deleted successfully!")
    return redirect('edit_property', pk=image.property.id)
