from django.db import DatabaseError
from .models import AppUser

class AppUserRepository:
    def get_queryset(self):
        """ 
        Getting data query besed on left join and right join to get all related data of 3 tables.
        """
        try:
            queryset = AppUser.objects.select_related('address')\
                                      .prefetch_related('customer_relationship')
            return queryset
        except DatabaseError as e:
            print(f"Database error: {e}")
            return AppUser.objects.none()  # return empty queryset as fallback
