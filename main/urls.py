from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrganizationViewSet, PracticeViewSet, PatientViewSet, ClaimViewSet, ProcedureViewSet, PaymentViewSet

router = DefaultRouter()
router.register('organizations', OrganizationViewSet)
router.register('practices', PracticeViewSet)
router.register('patients', PatientViewSet)
router.register('claims', ClaimViewSet)
router.register('procedures', ProcedureViewSet)
router.register('payments', PaymentViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
