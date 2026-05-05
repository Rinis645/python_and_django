from django.urls import path
from .views import (
    home_view, 
    add_contact_view, 
    list_contacts_view, 
    contact_detail_view,
    contact_update_view,
    contact_delete_view
)

urlpatterns = [
    path('', home_view, name='home'),
    path('add-contact/', add_contact_view, name='add_contact'),
    path('list/', list_contacts_view, name='list_contacts'),
    path('contact/<int:pk>/', contact_detail_view, name='contact_detail'),
    path('contact/<int:pk>/edit/', contact_update_view, name='contact_edit'),
    path('contact/<int:pk>/delete/', contact_delete_view, name='contact_delete'),
]
