from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, TravelPlanListCreateView, TravelPlanDetailView

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(), name='auth_register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Plans
    path('plans/', TravelPlanListCreateView.as_view(), name='plan_list_create'),
    path('plans/<int:pk>/', TravelPlanDetailView.as_view(), name='plan_detail'),
]
