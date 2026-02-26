import csv

from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify
from decimal import Decimal


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            phone_id = int(phone["id"])
            name = phone["name"].strip()
            image = phone["image"].strip()
            price = Decimal(phone["price"])
            release_date = phone["release_date"]
            lte_exists = phone["lte_exists"].strip().lower() == "true"
            slug = slugify(name)
            Phone.objects.update_or_create(
                id=phone_id,
                defaults={
                    "name": name,
                    "image": image,
                    "price": price,
                    "release_date": release_date,
                    "lte_exists": lte_exists,
                    "slug": slug,
                },
            )
