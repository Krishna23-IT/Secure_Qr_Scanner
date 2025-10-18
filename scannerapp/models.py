from django.db import models
from django.contrib.auth.models import User

class ScanResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    qr_image = models.ImageField(upload_to='qr_uploads/')
    scanned_url = models.URLField()
    result = models.CharField(max_length=20)  # Safe or Malicious
    scanned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.scanned_url} - {self.result}"
