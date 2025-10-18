from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from scannerapp.models import ScanResult
from django.shortcuts import render


@login_required
@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    total_users = User.objects.count()
    total_scans = ScanResult.objects.count()
    total_malicious = ScanResult.objects.filter(result="Malicious").count()
    safe_count = ScanResult.objects.filter(result="Safe").count()
    malicious_count = ScanResult.objects.filter(result="Malicious").count()
    recent_scans = ScanResult.objects.select_related('user').order_by('-scanned_at')[:10]
    users = User.objects.all()

    context = {
        'total_users': total_users,
        'total_scans': total_scans,
        'total_malicious': total_malicious,
        'safe_count': safe_count,
        'malicious_count': malicious_count,
        'recent_scans': recent_scans,
        'users': users,
    }
    return render(request, 'adminapp/dashboard.html', context)
