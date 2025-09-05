import time
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, filters
from .models import AppUser
from .serializers import AppUserSerializer
from .filters import AppUserFilter
from rest_framework.response import Response
from rest_framework import status
import logging
from .pagination import StandardResultsSetPagination

logger = logging.getLogger(__name__)

class AppUserView(generics.ListAPIView):
    serializer_class = AppUserSerializer
    filterset_class = AppUserFilter
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = ['id', 'first_name', 'last_name', 'customer_id', 'phone_number', 'birthday', 'created', 'last_updated',
                       'address_id', 'address_id__city', 'address_id__street', 'address_id__city_code', 'address_id__country',
                       'address_id__street_number', 'customer_relationship__points', 'customer_relationship__created',
                       'customer_relationship__last_activity']
    ordering = ['id']
    pagination_class = StandardResultsSetPagination
    # pagination_class.page_size = 200

    
    def get_queryset(self):
        try:
            logger.info("AppUserView get_queryset method called")
            return AppUser.objects.all().select_related('address_id')\
                .prefetch_related('customer_relationship')
        except Exception as e:
            logger.error(f"Error in AppUserView get_queryset method: {e}")
            return AppUser.objects.none()
    
    def list(self, request, *args, **kwargs):
        try:
            logger.info("AppUserView list method called to record benchmarking info")
            start_time = time.time()
            response = super().list(request, *args, **kwargs)
            elapsed = time.time() - start_time
            print(f"Query executed in {elapsed:.2f} seconds")
            logger.info(f"Query executed in {elapsed:.2f} seconds")
            return response
        except Exception as e:
            logger.error(f"Error in AppUserView list method: {e}")
            return Response(
            {"error": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )
    