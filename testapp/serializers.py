from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that num2 is not zero for division.
        """
        if data['operation'] == 'div' and data['num2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data