"""Fill the database with test data. Run from the folder with manage.py:

    python seed.py
"""
import os
import random

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth import get_user_model
from django.db import transaction

from franchise.models import Franchise, Franchisor, Worker

PASSWORD = "test12345"  # for local testing only

FRANCHISORS = [
    ("Burger Barn", "USA"),
    ("Coffee Corner", "Italy"),
    ("Pizza Planet", "Ukraine"),
    ("Fit Zone", "Germany"),
    ("Sushi Spot", "Japan"),
    ("Book Nook", "United Kingdom"),
    ("Bakery Bliss", "France"),
]

# username, first name, last name, company ("" means no company)
FRANCHISEES = [
    ("okovalenko", "Olena", "Kovalenko", "Kovalenko Group"),
    ("abondar", "Andrii", "Bondar", "Bondar Foods"),
    ("mshevchenko", "Maria", "Shevchenko", "MS Retail"),
    ("jsmith", "John", "Smith", "Smith & Sons"),
    ("lmuller", "Lena", "Muller", "Muller Holdings"),
    ("tmelnyk", "Taras", "Melnyk", "Melnyk Trade"),
    ("nkravchuk", "Nadiia", "Kravchuk", ""),
    ("pzhuk", "Pavlo", "Zhuk", ""),
    ("vlysak", "Viktoriia", "Lysak", "Lysak Partners"),
    ("rhorbach", "Roman", "Horbach", ""),
    ("ksydorenko", "Khrystyna", "Sydorenko", "Sydorenko & Co"),
    ("ybilyk", "Yurii", "Bilyk", ""),
    ("erossi", "Elena", "Rossi", "Rossi Ventures"),
    ("dpolishchuk", "Denys", "Polishchuk", ""),
    ("hmazur", "Halyna", "Mazur", "Mazur Invest"),
]

# Format: street, postcode, city, country
ADDRESSES = [
    "22 Khreshchatyk Street, 01001, Kyiv, Ukraine",
    "5 Velyka Vasylkivska Street, 01004, Kyiv, Ukraine",
    "34 Obolonskyi Avenue, 04205, Kyiv, Ukraine",
    "17 Saksahanskoho Street, 01033, Kyiv, Ukraine",
    "8 Mykoly Bazhana Avenue, 02140, Kyiv, Ukraine",
    "61 Antonovycha Street, 03150, Kyiv, Ukraine",
    "12 Rynok Square, 79008, Lviv, Ukraine",
    "45 Horodotska Street, 79016, Lviv, Ukraine",
    "3 Svobody Avenue, 79000, Lviv, Ukraine",
    "27 Kulparkivska Street, 79071, Lviv, Ukraine",
    "10 Derybasivska Street, 65026, Odesa, Ukraine",
    "33 Rishelievska Street, 65011, Odesa, Ukraine",
    "1 Arkadiiska Alley, 65009, Odesa, Ukraine",
    "72 Dmytra Yavornytskoho Avenue, 49000, Dnipro, Ukraine",
    "6 Sicheslavska Embankment, 49000, Dnipro, Ukraine",
    "19 Hlinky Street, 49000, Dnipro, Ukraine",
    "25 Sumska Street, 61000, Kharkiv, Ukraine",
    "40 Nauky Avenue, 61103, Kharkiv, Ukraine",
    "14 Soborna Street, 21050, Vinnytsia, Ukraine",
    "89 Keletska Street, 21029, Vinnytsia, Ukraine",
    "4 Sobornosti Street, 36000, Poltava, Ukraine",
    "11 Holovna Street, 58000, Chernivtsi, Ukraine",
    "7 Korzo Street, 88000, Uzhhorod, Ukraine",
    "16 Ruska Street, 46001, Ternopil, Ukraine",
    "2 Lesi Ukrainky Street, 43025, Lutsk, Ukraine",
    "30 Soborna Street, 33028, Rivne, Ukraine",
    "9 Nezalezhnosti Street, 76018, Ivano-Frankivsk, Ukraine",
    "21 Poshtova Street, 29000, Khmelnytskyi, Ukraine",
    "13 Kyivska Street, 10014, Zhytomyr, Ukraine",
    "18 Shevchenka Boulevard, 18000, Cherkasy, Ukraine",
]

# every 7th franchise has no owner yet
UNOWNED_EVERY = 7

FIRST_NAMES = ["Anna", "Ivan", "Sofia", "Dmytro", "Kateryna", "Maksym",
               "Yulia", "Oleh", "Iryna", "Bohdan"]
LAST_NAMES = ["Tkachenko", "Kravets", "Boiko", "Moroz", "Lysenko",
              "Marchenko", "Savchuk", "Rudenko", "Petrenko", "Hnatiuk"]
POSITIONS = ["Manager", "Cashier", "Cook", "Cleaner", "Shift lead"]
WORKER_COUNT = 120


def phone():
    return f"+38050{random.randint(1000000, 9999999)}"


@transaction.atomic
def seed():
    random.seed(1)
    User = get_user_model()

    franchisors = [
        Franchisor.objects.get_or_create(name=name, defaults={"country": country})[0]
        for name, country in FRANCHISORS
    ]

    franchisees = []
    for username, first, last, company in FRANCHISEES:
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "first_name": first,
                "last_name": last,
                "email": f"{username}@example.com",
                "company": company,
                "phone_number": phone(),
            },
        )
        if created:
            user.set_password(PASSWORD)
            user.save()
        franchisees.append(user)

    franchises = []
    for i, address in enumerate(ADDRESSES):
        owner = None
        if (i + 1) % UNOWNED_EVERY:
            owner = franchisees[i % len(franchisees)]
        franchise, _ = Franchise.objects.get_or_create(
            location=address,
            defaults={
                "franchisor": franchisors[i % len(franchisors)],
                "franchisee": owner,
            },
        )
        franchises.append(franchise)

    for i in range(WORKER_COUNT):
        Worker.objects.get_or_create(
            email=f"worker{i + 1}@example.com",
            defaults={
                "first_name": random.choice(FIRST_NAMES),
                "last_name": random.choice(LAST_NAMES),
                "phone_number": phone(),
                "position": random.choice(POSITIONS),
                "franchise": franchises[i % len(franchises)],
            },
        )

    print(f"Franchisors: {Franchisor.objects.count()}")
    print(f"Franchisees: {User.objects.count()} (including any admin accounts)")
    print(f"Franchises:  {Franchise.objects.count()}")
    print(f"Workers:     {Worker.objects.count()}")


if __name__ == "__main__":
    seed()