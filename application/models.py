from django.db import models

class Job(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected'),
    ]
    
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Applied')
    applied_date= models.DateField()
    notes=models.TextField(blank=True)
    
    
    def __str__(self):
        return f"{self.company} - {self.role}"


    