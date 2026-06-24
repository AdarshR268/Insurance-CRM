from django.urls import path
from . import views

urlpatterns = [
    path('campaign-list/', views.campaign_list, name='campaign_list'),
    path('add-client/<int:id>/', views.add_client, name='add_client'),

    path('client-list/', views.client_list, name='client_list'),
    path('edit-client/<int:id>/', views.edit_client, name='edit_client'),
    path('delete-client/<int:id>/', views.delete_client, name='delete_client'),

    path('profile/',views.profile,name='profile'),
    path('profile-update/', views.profile_update, name='profile_update'),
    

    path('reset-password/', views.reset_password, name='reset_password'),

    path('check-client-exists/', views.check_client_exists, name='check_client_exists'),
    path('check-client-edit-exists/', views.check_client_edit_exists, name='check_client_edit_exists'),


    path('check-profile-exists/', views.check_profile_exists, name='check_profile_exists'),

]