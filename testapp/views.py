from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API endpoint that allows calculations to be created, listed and retrieved.
    """
    def get(self, request):
        """
        List all calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

    def post(self, request):
        """
        Create a new calculation.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            if operation == 'add':
                result = num1 + num2
            elif operation == 'sub':
                result = num1 - num2
            elif operation == 'mul':
                result = num1 * num2
            elif operation == 'div':
                if num2 == 0:
                    return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.validated_data['result'] = result
            serializer.save(result=result)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CalculationDetailAPIView(APIView):
    """
    Retrieve, update or delete a calculation instance.
    """
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
         calculation = self.get_object(pk)
         serializer = CalculationSerializer(calculation, data=request.data)

         if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            if operation == 'add':
                result = num1 + num2
            elif operation == 'sub':
                result = num1 - num2
            elif operation == 'mul':
                result = num1 * num2
            elif operation == 'div':
                if num2 == 0:
                    return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.validated_data['result'] = result
            serializer.save(result=result)

            return Response(serializer.data)
         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):
        calculation = self.get_object(pk)
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)