from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('SuperAdmin', 'SuperAdmin'),
        ('OrgAdmin', 'OrgAdmin'),
        ('PracticeUser', 'PracticeUser'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='PracticeUser')

    def __str__(self):
        return f'{self.username} ({self.role})'



class Organization(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Practice(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Patient(models.Model):
    practice = models.ForeignKey(Practice, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Claim(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=[('pending', 'Pending'), ('approved', 'Approved'), ('denied', 'Denied')])
    date_submitted = models.DateField()

    def __str__(self):
        return f"Claim #{self.id} for {self.patient}"

class Procedure(models.Model):
    claim = models.ForeignKey(Claim, related_name='procedures', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Payment(models.Model):
    claim = models.ForeignKey(Claim, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    date_paid = models.DateField()

    def __str__(self):
        return f"Payment for Claim #{self.claim.id}"
