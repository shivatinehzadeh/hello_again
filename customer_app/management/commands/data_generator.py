import random, string
from datetime import datetime, timedelta, date
from django.core.management.base import BaseCommand
from customer_app.models import AppUser, Address, CustomerRelationship

FIRST_NAMES = ["Emma","Olivia","Ava","Noah","Liam","Mia","Sophia","Amelia","Lucas","Elijah","Mila","Leo",
               "Hannah","Lena","Marie","Lukas","Felix","Paul","Anna","Maximilian"]
LAST_NAMES = ["Müller","Schmidt","Schneider","Fischer","Weber","Wagner","Becker","Hoffmann","Schäfer","Koch",
              "Bauer","Klein","Wolf","Schröder","Neumann","Schwarz","Zimmermann"]
STREETS = ["Hauptstraße","Bahnhofstraße","Gartenweg","Ringstraße","Dorfstraße","Schulstraße","Waldweg"]
CITIES = [("1010","Wien"),("2000","Stockerau"),("5020","Salzburg"),("4020","Linz"),("6020","Innsbruck")]
COUNTRIES = ["Austria","Germany","Switzerland"]

def rand_phone():
    return "+43" + "".join(random.choices(string.digits, k=9))

def rand_customer_id():
    return "C-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=10))

def rand_birthday():
    start = date(1950,1,1)
    return start + timedelta(days=random.randint(0, 500000))

class Command(BaseCommand):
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

            # addresses
            addr_objs = []
            for _ in range(number_count):
                code, city = random.choice(CITIES)
                addr = Address(
                    street=random.choice(STREETS),
                    street_number=str(random.randint(1, 220)),
                    city_code=code, city=city, country=random.choice(COUNTRIES),
                )
                addr_objs.append(addr)
            Address.objects.bulk_create(addr_objs, batch_size=10_000)
            addr_ids = list(Address.objects.order_by("-id").values_list("id", flat=True)[:number_count])
            addr_ids.reverse()

            # users
            user_objs = []
            genders = ["male","female","diverse"]
            for i in range(number_count):
                fn = random.choice(FIRST_NAMES)
                ln = random.choice(LAST_NAMES)
                user_objs.append(AppUser(
                    first_name=fn, last_name=ln, gender=random.choice(genders),
                    customer_id=rand_customer_id(), phone_number=rand_phone(),
                    birthday=rand_birthday(), address_id=addr_objs[i]
                ))
            AppUser.objects.bulk_create(user_objs, batch_size=10_000)
            user_ids = list(AppUser.objects.order_by("-id")[:number_count])
            user_ids.reverse()

            # relationships
            rel_objs = []
            now = datetime.now()
            for user_id in user_ids:
                created_dt = now - timedelta(days=random.randint(0, 1500))
                last_act = created_dt + timedelta(days=random.randint(0, 365))
                rel_objs.append(CustomerRelationship(
                    appuser_id=user_id, points=random.randint(0, 5000),
                    created=created_dt, last_activity=last_act,
                ))
            CustomerRelationship.objects.bulk_create(rel_objs, batch_size=10_000)

            created_users += number_count
            self.stdout.write(self.style.SUCCESS(f"Inserted {created_users:,}/{total:,}"))