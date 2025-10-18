from django import forms
from .models import ScanResult

class QRUploadForm(forms.ModelForm):
    class Meta:
        model = ScanResult
        fields = ['qr_image']
