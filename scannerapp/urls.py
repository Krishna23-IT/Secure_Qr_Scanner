from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.urls import path, include

urlpatterns = [
    path('', views.home, name='home'), 
    path('login/', views.user_login, name='login'), 
    path('register/', views.user_register, name='register'),
    path('upload/', views.upload_qr, name='upload_qr'),
    path('result/<int:scan_id>/', views.scan_result_view, name='scan_result'), 
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('adminapp/', include('adminapp.urls')),
    path('contact/', views.contact_page, name='contact'),
    path('about/', views.about_page, name='about'),
    path('webcam-scan/', views.webcam_scan, name='webcam_scan'),  # ✅ new
    path('process-webcam-scan/', views.process_webcam_scan, name='process_webcam_scan'),
    #path('history/', views.history_view, name='history'),
]
