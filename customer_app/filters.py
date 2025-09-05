import django_filters
from .models import AppUser


class AppUserFilter(django_filters.FilterSet):
    created = django_filters.DateTimeFilter(field_name='created', lookup_expr='exact')
    created_after = django_filters.DateTimeFilter(field_name='created', lookup_expr='gte')
    created_before = django_filters.DateTimeFilter(field_name='created', lookup_expr='lte')
    last_updated = django_filters.DateTimeFilter(field_name='last_updated', lookup_expr='exact')
    last_updated_after = django_filters.DateTimeFilter(field_name='last_updated', lookup_expr='gte')
    last_updated_before = django_filters.DateTimeFilter(field_name='last_updated', lookup_expr='lte')
    
    city = django_filters.CharFilter(field_name='address_id__city', lookup_expr='icontains')
    street = django_filters.CharFilter(field_name='address_id__street', lookup_expr='icontains')
    city_code = django_filters.CharFilter(field_name='address_id__city_code', lookup_expr='icontains')
    country = django_filters.CharFilter(field_name='address_id__country', lookup_expr='icontains')
    street_number = django_filters.NumberFilter(field_name='address_id__street_number', lookup_expr='icontains')
    address_id = django_filters.NumberFilter(field_name='address_id__id', lookup_expr='icontains')

    points = django_filters.NumberFilter(field_name='customer_relationship__points', lookup_expr='exact')
    points_min = django_filters.NumberFilter(field_name='customer_relationship__points', lookup_expr='gte')
    points_max = django_filters.NumberFilter(field_name='customer_relationship__points', lookup_expr='lte')
    customer_created = django_filters.DateTimeFilter(field_name='customer_relationship__created', lookup_expr='exact')
    customer_created_after = django_filters.DateTimeFilter(field_name='customer_relationship__created', lookup_expr='gte')
    customer_created_before = django_filters.DateTimeFilter(field_name='customer_relationship__created', lookup_expr='lte')
    last_activity = django_filters.DateTimeFilter(field_name='customer_relationship__last_activity', lookup_expr='exact')
    last_activity_after = django_filters.DateTimeFilter(field_name='customer_relationship__last_activity', lookup_expr='gte')
    last_activity_before = django_filters.DateTimeFilter(field_name='customer_relationship__last_activity', lookup_expr='lte')

    class Meta:
        model = AppUser
        fields = [
            'id', 'first_name', 'last_name', 'gender', 'customer_id', 'phone_number', 'birthday',
            'address_id', 'created','created_before','created_after','last_updated',
            'last_updated_before', 'last_updated_after',
            'city', 'street', 'city_code', 'country', 'street_number',
            'points', 'points_min', 'points_max', 'customer_created_after',
            'customer_created_before', 'customer_created', 'last_activity_after',
            'last_activity_before','last_activity'
        ]
