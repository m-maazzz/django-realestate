from django.urls import path
from . import views as cbv_views

urlpatterns = [
   
    # path('cbv/properties/', cbv_views.PropertyListView.as_view(), name='property_list_cbv'),
    path('cbv/properties/', cbv_views.property_list, name='property_list_cbv'),
    path('cbv/properties/<int:pk>/', cbv_views.property_detail, name='property_detail_cbv'),
    path('dashboard/', cbv_views.inquiry_dashboard, name='inquiry_dashboard'),
    path('favorites/toggle/<int:property_id>/', cbv_views.toggle_favorite, name='toggle_favorite'),
    path('favorites', cbv_views.my_favorites, name='my_favorites'),
    path('agent/properties/', cbv_views.agent_properties, name='agent_properties'),
    path('agent/properties/add/', cbv_views.add_property, name='add_property'),
    path('agent/properties/edit/<int:pk>/', cbv_views.edit_property, name='edit_property'),
    path('agent/properties/delete/<int:pk>/', cbv_views.delete_property, name='delete_property'),
    path('agent/properties/image/delete/<int:image_id>/', cbv_views.delete_property_image, name='delete_property_image'),

]
