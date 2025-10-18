from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth.models import User

from .forms import QRUploadForm
from .models import ScanResult
from PIL import Image
import pyzbar.pyzbar as pyzbar
import joblib
import json

from ml_model.url_features import extract_features
from pyzbar.pyzbar import decode

# Load ML model and vectorizer
model = joblib.load('ml_model/model.pkl')
vectorizer = joblib.load('ml_model/vectorizer.pkl')


def home(request):
    return render(request, 'scannerapp/home.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('upload_qr')
        else:
            return render(request, 'scannerapp/login.html', {'error': 'Invalid credentials'})
    return render(request, 'scannerapp/login.html')


def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'scannerapp/register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')

    return render(request, 'scannerapp/register.html')


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def upload_qr(request):
    if request.method == 'POST':
        form = QRUploadForm(request.POST, request.FILES)
        if form.is_valid():
            scan = form.save(commit=False)
            scan.user = request.user
            image = Image.open(scan.qr_image)
            decoded = pyzbar.decode(image)
            if decoded:
                url = decoded[0].data.decode('utf-8')
                scan.scanned_url = url
                features = vectorizer.transform([url])
                prediction = model.predict(features)[0]
                scan.result = 'Safe' if prediction == 1 else 'Malicious'
                scan.save()
                return redirect('scan_result', scan_id=scan.id)
            else:
                return render(request, 'scannerapp/upload.html', {'form': form, 'error': 'Invalid QR code'})
    else:
        form = QRUploadForm()
    return render(request, 'scannerapp/upload.html', {'form': form})


@login_required
def scan_result_view(request, scan_id):
    scan = get_object_or_404(ScanResult, id=scan_id)
    image_path = scan.qr_image.path
    image = Image.open(image_path)
    decoded = decode(image)

    if decoded:
        url = decoded[0].data.decode("utf-8")
        scan.scanned_url = url
        features = vectorizer.transform([url])
        prediction = model.predict(features)[0]
        scan.result = "Malicious" if prediction == 1 else "Safe"
        scan.save()
    else:
        scan.scanned_url = "Invalid QR Code"
        scan.result = "Unknown"
        scan.save()

    return render(request, 'scannerapp/scan_result.html', {'scan': scan})


def contact_page(request):
    return render(request, 'scannerapp/contact.html')


def about_page(request):
    return render(request, 'scannerapp/about.html')


# ✅ Webcam QR Scan Page
@login_required
def webcam_scan(request):
    return render(request, 'scannerapp/webcam_scan.html')


# ✅ Process scanned data via webcam (from JS fetch POST)
@csrf_exempt
@login_required
def process_webcam_scan(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            url = data.get('url', '').strip().lower()

            print("🛠️ Received URL from webcam:", url)  # Add this line

            if not url:
                return JsonResponse({'error': 'No URL provided'}, status=400)

            features = vectorizer.transform([url])
            prediction = model.predict(features)[0]
            result = 'Safe' if prediction == 0 else 'Malicious'

            scan = ScanResult.objects.create(
                user=request.user,
                scanned_url=url,
                result=result
            )

            print("✅ Prediction result:", result)  # Add this line

            return JsonResponse({
                'url': url,
                'result': result,
                'scanned_at': scan.scanned_at.strftime('%Y-%m-%d %H:%M:%S')
            })
        except Exception as e:
            print("❌ Error:", str(e))  # Add this line
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)
