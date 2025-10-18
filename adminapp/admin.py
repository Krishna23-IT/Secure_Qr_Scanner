from django.contrib import admin
from django.contrib.admin import AdminSite
from scannerapp.models import ScanResult
from django.contrib.auth.models import User

class MyAdminSite(AdminSite):
    site_header = 'Secure QR Scanner Admin'
    site_title = 'Secure QR Scanner Portal'
    index_title = 'Welcome to Secure QR Scanner Dashboard'

admin_site = MyAdminSite(name='myadmin')

# Register models
admin_site.register(User)
admin_site.register(ScanResult)
