from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the user for API requests
        self.list_url = reverse('calculation-list')

    def test_get_endpoint(self):
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 10.0)
        self.assertEqual(response.data[0]['num2'], 5.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 15.0)
            
    def test_post_endpoint_addition_positive(self):
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 15.7)

    def test_post_endpoint_addition_positive_negative(self):
        data = {'num1': 10.5, 'num2': -5.2, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.3)

    def test_post_endpoint_addition_invalid_input(self):
        data = {'num1': 'abc', 'num2': 5.2, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)
        self.assertIn('num1', response.data)

    def test_post_endpoint_addition_null_input(self):
        data = {'num1': None, 'num2': 5.2, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)
        self.assertIn('num1', response.data)

    def test_post_endpoint_subtraction_positive(self):
        data = {'num1': 10.5, 'num2': 5.25, 'operation': 'sub'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.25)

    def test_post_endpoint_subtraction_negative(self):
        data = {'num1': 10.0, 'num2': -5.0, 'operation': 'sub'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 15.0)

    def test_post_endpoint_subtraction_invalid_operand(self):
        data = {'num1': 10.5, 'num2': 'abc', 'operation': 'sub'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)
        self.assertIn('num2', response.data)

    def test_post_endpoint_subtraction_missing_operand(self):
         data = {'num1': 10.5, 'operation': 'sub'}
         response = self.client.post(self.list_url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertIn('num2', response.data)
         self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiplication_positive(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'mul'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 10.0)

    def test_post_endpoint_multiplication_negative(self):
        data = {'num1': -2.5, 'num2': -4.0, 'operation': 'mul'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 10.0)

    def test_post_endpoint_multiplication_large_numbers(self):
        data = {'num1': 1.7976931348623157E+308, 'num2': 2.0, 'operation': 'mul'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)  # Expect 400 due to serializer validation. 500 for server errors
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiplication_null_input(self):
        data = {'num1': 2.5, 'num2': None, 'operation': 'mul'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)
        self.assertIn('num2', response.data)

    def test_post_endpoint_division_valid(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'div'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_division_negative(self):
        data = {'num1': -10.0, 'num2': -2.0, 'operation': 'div'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'div'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", response.data['non_field_errors'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_division_non_numeric_input(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'div'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)