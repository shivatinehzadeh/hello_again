import hashlib
import json
import logging
import time

from django.core.cache import cache
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.conf import settings
from .filters import AppUserFilter
from .pagination import StandardResultsSetPagination
from .repository import AppUserRepository
from .serializers import AppUserSerializer

logger = logging.getLogger(__name__)

class AppUserView(generics.ListAPIView):
    """
    API endpoint for retrieving AppUser list with filtering, ordering,
    pagination, and optimized caching of serialized responses.
    """
    serializer_class = AppUserSerializer
    filterset_class = AppUserFilter
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = AppUserSerializer.Meta.fields + ['address__city', 'address__street', 'address__city_code', 'address__country',
                       'address__street_number', 'customer_relationship__points', 'customer_relationship__created',
                       'customer_relationship__last_activity']
    ordering = ['id']
    pagination_class = StandardResultsSetPagination
    permission_classes =[AllowAny]
    
    def get_queryset(self):
        repo = AppUserRepository()
        return repo.get_queryset()

    def get_cache_key(self):
        """
        Generate a cache key including filters, ordering, and pagination.
        This ensures different queries are cached separately.
        """
        return f"AppUserView:{self.request.get_full_path()}"
    
    
    def list(self, request, *args, **kwargs):
        """
        List method for retrieving AppUser data with caching.

        - Measures and logs execution time for benchmarking purposes.
        - Uses query parameters to generate a cache key.
        - Returns cached data if available.
        - Skips caching when running in testing mode.
        """
        try:
            
            if settings.TESTING:
                # Skip caching in tests
                return super().list(request, *args, **kwargs)
            
            
            logger.info("AppUserView list method called to record benchmarking info")
            start_time = time.time()

            # Create a cache key based on query params
            query_params_str = json.dumps(request.query_params, sort_keys=True)
            cache_key = f"appuser_list_{hashlib.md5(query_params_str.encode()).hexdigest()}"

            # Try fetching from cache
            cached_data = cache.get(cache_key)
            if cached_data:
                logger.info("Returning cached response")
                print(f"Query executed in {time.time() - start_time:.2f} seconds (cached)")
                return Response(cached_data)

            # Serialize queryset and cache response for 5 minutes
            response = super().list(request, *args, **kwargs)

            cache.set(cache_key, response.data, timeout=300)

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
