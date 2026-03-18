from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import TravelPlan
from .serializers import UserSerializer, TravelPlanSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserSerializer

class TravelPlanListCreateView(generics.ListCreateAPIView):
    serializer_class = TravelPlanSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return TravelPlan.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        # Here we will later trigger the original test_travelplanner logic.
        # For now, we just save the prompt as pending.
        plan = serializer.save(user=self.request.user, status='pending')
        # Simulate an immediate sync generation or trigger a celery task
        # plan.plan_content = generate_travel_plan(plan.prompt)
        # plan.status = 'success'
        # plan.save()

class TravelPlanDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = TravelPlanSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return TravelPlan.objects.filter(user=self.request.user)
