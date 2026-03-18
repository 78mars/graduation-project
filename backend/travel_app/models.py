from django.db import models
from django.contrib.auth.models import User

class TravelPlan(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='travel_plans')
    prompt = models.TextField(help_text="The original query from the user")
    plan_content = models.JSONField(null=True, blank=True, help_text="The generated JSON plan data")
    status = models.CharField(max_length=50, default='pending', help_text="pending, success, unsat_failed")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Plan {self.id} for {self.user.username}"
