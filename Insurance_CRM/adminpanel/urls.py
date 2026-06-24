from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    
    path('adminhome', views.adminhome, name='adminhome'),
    path('agenthome', views.agenthome, name='agenthome'),

    path('add-agent', views.add_agent, name='add_agent'),
    path('view-agents', views.view_agents, name='view_agents'),
    path('delete-agent/<int:id>/',views.delete_agent,name='delete_agent'),
    path('edit-agent/<int:id>/',views.edit_agent,name='edit_agent'),

    path('add-campaign', views.add_campaign, name='add_campaign'),
    path('view-campaigns', views.view_campaigns, name='view_campaigns'),
    path('edit-campaign/<int:id>/',views.edit_campaign,name='edit_campaign'),
    path('delete-campaign/<int:id>/',views.delete_campaign,name='delete_campaign'),

    path('all-clients/', views.all_clients, name='all_clients'),
    path('agent-clients/<int:id>/', views.agent_clients, name='agent_clients'),
    path('campaign-clients/<int:id>/', views.campaign_clients, name='campaign_clients'),


    path('check-username/', views.check_username, name='check_username'),
    path('check-email/', views.check_email, name='check_email'),
    path('check-phone/', views.check_phone, name='check_phone'),

    path('check-campaign-name/', views.check_campaign_name, name='check_campaign_name'),

]