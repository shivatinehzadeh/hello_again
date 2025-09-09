from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.test import APIClient
from customer_app.models import AppUser, Address, CustomerRelationship

class AppUserAPITests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        addr = Address.objects.create(
            street="Main", street_number=1, city_code="1010", city="Wien", country="Austria"
        )
        self.user = AppUser.objects.create(
            first_name="Test", last_name="User", gender="m",
            customer_id="C-12345", phone_number="+491234567",
            birthday="1990-01-01", address=addr
        )
        relationship = CustomerRelationship.objects.create(points=100, app_user=self.user)


    def test_list_users_success(self):
        url = reverse('api_urls:appuser-list-info')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['first_name'], "Test")
        
        
    def test_filter_by_name_success(self):
        url = reverse("api_urls:appuser-list-info") + "?first_name=Test"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['results'][0]["first_name"], "Test")


    def test_address_in_response_success(self):
        url = reverse("api_urls:appuser-list-info")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('address', response.data['results'][0])
        self.assertEqual(response.data['results'][0]['address']["city"], "Wien")
        

    def test_customer_relationship_in_response_success(self):
        url = reverse("api_urls:appuser-list-info")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('customer_relationships', response.data['results'][0])
        self.assertEqual(response.data['results'][0]['customer_relationships'][0]["points"], 100)


    def test_ordering_by_first_name_success(self):
        url = reverse("api_urls:appuser-list-info") + "?ordering=points"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    
    def test_multiple_customer_relationships_success(self):
        CustomerRelationship.objects.create(points=50, app_user=self.user)
        url = reverse("api_urls:appuser-list-info")
        response = self.client.get(url)
        self.assertEqual(len(response.data['results'][0]['customer_relationships']), 2)

            
    def test_pagination_success(self):
        addr = Address.objects.create(street="Second", street_number=2, city_code="1020",
                                      city="Graz", country="Austria")
        for i in range(10):  
            AppUser.objects.create(
                first_name=f"User{i}", last_name="Test", gender="f",
                customer_id=f"C-999{i}", phone_number=f"+43123456{i}",
                birthday="1990-01-01", address=addr
            )

        url = reverse("api_urls:appuser-list-info") + "?page=1&page_size=5"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 5) 

        url = reverse("api_urls:appuser-list-info") + "?page=2&page_size=5"
        response = self.client.get(url)
        self.assertEqual(len(response.data['results']), 5)


    def test_filter_and_ordering_combined_success(self):
        addr = Address.objects.create(street="Second",
                                      street_number=2, city_code="1020", city="Graz",
                                      country="Austria")
    
        user1 = AppUser.objects.create(first_name="Alice",
                                    last_name="Zeta", gender="f", customer_id="C-200", 
                                    phone_number="+431234001", birthday="1990-01-01", address=addr)
        user2 = AppUser.objects.create(first_name="Alice", 
                                    last_name="Beta", gender="f", customer_id="C-201",
                                    phone_number="+431234002", birthday="1990-01-01", address=addr)
        
        url = reverse("api_urls:appuser-list-info") + "?first_name=Alice&ordering=last_name"
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(all(user['first_name'] == "Alice" for user in response.data['results']))
        
        last_names = [user['last_name'] for user in response.data['results']]
        self.assertEqual(last_names, sorted(last_names))
    
    
    def test_filter_by_name_failed(self):
        url = reverse("api_urls:appuser-list-info") + "?first_name=Shiva"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 0)
        