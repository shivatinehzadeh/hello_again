from rest_framework import serializers
from .models import AppUser, Address, CustomerRelationship


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'
        
        
class CustomerRelationshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerRelationship
        fields = '__all__'


class AppUserSerializer(serializers.ModelSerializer):
    #Using nested serializer for gathering all data of three tables
    address = AddressSerializer(read_only=True)
    customer_relationships = CustomerRelationshipSerializer(source='customer_relationship', read_only=True, many=True)
    class Meta:
        model = AppUser
        fields = ['id','first_name', 'last_name', 'gender', 'customer_id', 'phone_number', 'birthday',
                        'address','created', 'last_updated','address','customer_relationships']
        