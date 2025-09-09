import logging
import random
import string
from datetime import date, datetime, timedelta

from django.core.management.base import BaseCommand
from django.db import IntegrityError, transaction

from customer_app.models import AppUser, Address, CustomerRelationship

logger = logging.getLogger(__name__)


FIRST_NAMES = ["Emma","Olivia","Ava","Noah","Liam","Mia","Sophia","Amelia","Lucas","Elijah","Mila","Leo",
               "Hannah","Lena","Marie","Lukas","Felix","Paul","Anna","Maximilian"]
LAST_NAMES = ["Müller","Schmidt","Schneider","Fischer","Weber","Wagner","Becker","Hoffmann","Schäfer","Koch",
              "Bauer","Klein","Wolf","Schröder","Neumann","Schwarz","Zimmermann"]
STREETS = ["Hauptstraße","Bahnhofstraße","Gartenweg","Ringstraße","Dorfstraße","Schulstraße","Waldweg"]
CITIES = [("1010","Wien"),("2000","Stockerau"),("5020","Salzburg"),("4020","Linz"),("6020","Innsbruck")]
COUNTRIES = ["Austria","Germany","Switzerland"]
GENDERS = ["male","female","diverse"]

used_phones = set()
def rand_phone():
    while True:
        phone = "+43" + "".join(random.choices(string.digits, k=9))
        if phone not in used_phones:
            used_phones.add(phone)
            return phone

def rand_customer_id():
    return "C-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=10))

def rand_birthday():
    start = date(1950,1,1)
    return start + timedelta(days=random.randint(0, 500000))


def create_address(number_count):
    addr_objs = []
    addr_objs = [
        Address(
            street=random.choice(STREETS),
            street_number=str(random.randint(1, 220)),
            city_code=code, city=city, country=random.choice(COUNTRIES),
        )
        for code, city in random.choices(CITIES, k=number_count)
    ]
    return Address.objects.bulk_create(addr_objs, batch_size=10_000)
            

def create_user(number_count,create_address_batch):
    max_retries=3
    for attempt in range(1, max_retries + 1):
        try:
            user_objs = [
                AppUser(
                    first_name=random.choice(FIRST_NAMES),
                    last_name=random.choice(LAST_NAMES),
                    gender=random.choice(GENDERS),
                    customer_id=rand_customer_id(),
                    phone_number=rand_phone(),
                    birthday=rand_birthday(),
                    address=create_address_batch[i],
                )
                for i in range(number_count)
            ]
            with transaction.atomic():
                created_users_batch = AppUser.objects.bulk_create(user_objs, batch_size=10_000)
                return created_users_batch
            break
        except IntegrityError as e:
            logger.warning(f"IntegrityError on attempt {attempt}: {e}")
            if attempt == max_retries:
                logger.error("Max retries reached. Giving up.")
                raise
    
    
def create_customer_relation(created_users_batch):
    rel_objs = []
    now = datetime.now()
    for user in created_users_batch:
        created_dt = now - timedelta(days=random.randint(0, 1500))
        last_act = created_dt + timedelta(days=random.randint(0, 365))
        rel_objs.append(CustomerRelationship(
            app_user=user, points=random.randint(0, 5000),
            created=created_dt, last_activity=last_act,
        ))
    CustomerRelationship.objects.bulk_create(rel_objs, batch_size=10_000)

class Command(BaseCommand):
    """ 
    Generate data of for 3 tables based on some randome data with batching for bulk craete 
    """
    
    help = "Generate large demo dataset"

    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, default=3_000_000)
        parser.add_argument("--batch", type=int, default=20_000)

    def handle(self, *args, **opts):
        total = opts["count"]
        batch_size = opts["batch"]
        created_users = 0
        self.stdout.write(self.style.NOTICE(f"Creating {total:,} users in batches of {batch_size:,}"))

        while created_users < total:
            number_count = min(batch_size, total - created_users)

            # create addresses
            create_address_batch = create_address(number_count)
            
            # create users
            created_users_batch = create_user(number_count, create_address_batch)
            
            # create customer relationships
            create_customer_relation(created_users_batch)
            
            created_users += number_count
            self.stdout.write(self.style.SUCCESS(f"Inserted {created_users:,}/{total:,}"))