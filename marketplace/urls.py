from django.urls import path
from . import views

urlpatterns = [
    # Web interface routes
    path('', views.index_view, name='index'),
    path('auth/', views.auth_view, name='auth'),
    path('requester/', views.requester_dashboard, name='requester'),
    path('operator/', views.operator_dashboard, name='operator'),
    path('admin/', views.admin_dashboard, name='admin'),
    path('blockchain/', views.blockchain_view, name='blockchain'),
    
    # Authentication routes
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    
    # API routes
    path('api/jobs/', views.api_jobs, name='api_jobs'),
    path('api/jobs/<int:job_id>/', views.api_job_detail, name='api_job_detail'),
    path('api/jobs/<int:job_id>/bid/', views.api_place_bid, name='api_place_bid'),
    path('api/jobs/<int:job_id>/submit/', views.api_submit_work, name='api_submit_work'),
    path('api/submissions/<int:submission_id>/verify/', views.api_verify_work, name='api_verify_work'),
    path('api/bids/<int:bid_id>/accept/', views.api_accept_bid, name='api_accept_bid'),
    path('api/jobs/create/', views.api_create_job, name='api_create_job'),
    path('api/admin/stats/', views.api_admin_stats, name='api_admin_stats'),
]
