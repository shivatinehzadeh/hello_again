from django.db import models

class AppUser(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    customer_id = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    created = models.DateTimeField(auto_now_add=True)
    address = models.ForeignKey('Address', on_delete=models.CASCADE, related_name='appusers')
    birthday = models.DateField()
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'app_user'
        indexes = [
            models.Index(fields=['first_name']),
            models.Index(fields=['last_name']),
            models.Index(fields=['customer_id']),
            models.Index(fields=['first_name', 'last_name']),   
        ]
    
class Address(models.Model):
    street = models.CharField(max_length=100)
    street_number = models.IntegerField()
    city_code = models.CharField(max_length=10)
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'address'
        indexes = [
            models.Index(fields=['city']),
            models.Index(fields=['country']),
            models.Index(fields=['street'])

        ]
    
class CustomerRelationship(models.Model):
    app_user = models.ForeignKey(AppUser, on_delete=models.CASCADE, related_name='customer_relationship')
    points = models.IntegerField()
    created = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'customer_relationship'
        indexes = [
            models.Index(fields=['points']),
            models.Index(fields=['app_user','points']),
            models.Index(fields=['last_activity']),
        ]
    