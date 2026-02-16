from django.contrib import admin
from .models import Organization, Practice, Patient, Claim, Procedure, Payment, CustomUser

admin.site.register(Organization)
admin.site.register(Practice)
admin.site.register(Patient)
admin.site.register(Claim)
admin.site.register(Procedure)
admin.site.register(Payment)
admin.site.register(CustomUser)
