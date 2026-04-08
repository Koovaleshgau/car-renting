from django.core.management.base import BaseCommand
from rental.models import Car


class Command(BaseCommand):
    help = 'Populate the database with 50+ sample car records.'

    def handle(self, *args, **options):
        car_list = [
            {'brand': 'Toyota', 'model': 'Camry', 'category': 'Sedan', 'price_per_day': 50.00},
            {'brand': 'Toyota', 'model': 'Corolla', 'category': 'Sedan', 'price_per_day': 40.00},
            {'brand': 'Toyota', 'model': 'RAV4', 'category': 'SUV', 'price_per_day': 65.00},
            {'brand': 'Toyota', 'model': 'Highlander', 'category': 'SUV', 'price_per_day': 80.00},
            {'brand': 'Toyota', 'model': 'Prius', 'category': 'Hybrid', 'price_per_day': 55.00},
            {'brand': 'Honda', 'model': 'Civic', 'category': 'Sedan', 'price_per_day': 45.00},
            {'brand': 'Honda', 'model': 'Accord', 'category': 'Sedan', 'price_per_day': 52.00},
            {'brand': 'Honda', 'model': 'CR-V', 'category': 'SUV', 'price_per_day': 70.00},
            {'brand': 'Honda', 'model': 'Pilot', 'category': 'SUV', 'price_per_day': 85.00},
            {'brand': 'Honda', 'model': 'Fit', 'category': 'Hatchback', 'price_per_day': 35.00},
            {'brand': 'Hyundai', 'model': 'Elantra', 'category': 'Sedan', 'price_per_day': 42.00},
            {'brand': 'Hyundai', 'model': 'Sonata', 'category': 'Sedan', 'price_per_day': 48.00},
            {'brand': 'Hyundai', 'model': 'Tucson', 'category': 'SUV', 'price_per_day': 68.00},
            {'brand': 'Hyundai', 'model': 'Santa Fe', 'category': 'SUV', 'price_per_day': 78.00},
            {'brand': 'Hyundai', 'model': 'Kona', 'category': 'Crossover', 'price_per_day': 60.00},
            {'brand': 'Ford', 'model': 'Focus', 'category': 'Sedan', 'price_per_day': 41.00},
            {'brand': 'Ford', 'model': 'Fusion', 'category': 'Sedan', 'price_per_day': 49.00},
            {'brand': 'Ford', 'model': 'Escape', 'category': 'SUV', 'price_per_day': 69.00},
            {'brand': 'Ford', 'model': 'Explorer', 'category': 'SUV', 'price_per_day': 90.00},
            {'brand': 'Ford', 'model': 'Mustang', 'category': 'Sports', 'price_per_day': 120.00},
            {'brand': 'Chevrolet', 'model': 'Malibu', 'category': 'Sedan', 'price_per_day': 46.00},
            {'brand': 'Chevrolet', 'model': 'Cruze', 'category': 'Sedan', 'price_per_day': 38.00},
            {'brand': 'Chevrolet', 'model': 'Equinox', 'category': 'SUV', 'price_per_day': 72.00},
            {'brand': 'Chevrolet', 'model': 'Traverse', 'category': 'SUV', 'price_per_day': 88.00},
            {'brand': 'Chevrolet', 'model': 'Camaro', 'category': 'Sports', 'price_per_day': 130.00},
            {'brand': 'BMW', 'model': '3 Series', 'category': 'Sedan', 'price_per_day': 110.00},
            {'brand': 'BMW', 'model': '5 Series', 'category': 'Sedan', 'price_per_day': 145.00},
            {'brand': 'BMW', 'model': 'X3', 'category': 'SUV', 'price_per_day': 160.00},
            {'brand': 'BMW', 'model': 'X5', 'category': 'SUV', 'price_per_day': 190.00},
            {'brand': 'BMW', 'model': 'i3', 'category': 'Electric', 'price_per_day': 140.00},
            {'brand': 'Mercedes-Benz', 'model': 'C-Class', 'category': 'Sedan', 'price_per_day': 150.00},
            {'brand': 'Mercedes-Benz', 'model': 'E-Class', 'category': 'Sedan', 'price_per_day': 185.00},
            {'brand': 'Mercedes-Benz', 'model': 'GLA', 'category': 'SUV', 'price_per_day': 175.00},
            {'brand': 'Mercedes-Benz', 'model': 'GLE', 'category': 'SUV', 'price_per_day': 210.00},
            {'brand': 'Mercedes-Benz', 'model': 'EQC', 'category': 'Electric SUV', 'price_per_day': 220.00},
            {'brand': 'Nissan', 'model': 'Sentra', 'category': 'Sedan', 'price_per_day': 39.00},
            {'brand': 'Nissan', 'model': 'Altima', 'category': 'Sedan', 'price_per_day': 47.00},
            {'brand': 'Nissan', 'model': 'Rogue', 'category': 'SUV', 'price_per_day': 67.00},
            {'brand': 'Nissan', 'model': 'Murano', 'category': 'SUV', 'price_per_day': 82.00},
            {'brand': 'Nissan', 'model': 'Leaf', 'category': 'Electric', 'price_per_day': 95.00},
            {'brand': 'Kia', 'model': 'Optima', 'category': 'Sedan', 'price_per_day': 44.00},
            {'brand': 'Kia', 'model': 'Sportage', 'category': 'SUV', 'price_per_day': 66.00},
            {'brand': 'Kia', 'model': 'Sorento', 'category': 'SUV', 'price_per_day': 79.00},
            {'brand': 'Kia', 'model': 'Soul', 'category': 'Hatchback', 'price_per_day': 48.00},
            {'brand': 'Kia', 'model': 'Niro', 'category': 'Crossover', 'price_per_day': 76.00},
            {'brand': 'Mazda', 'model': 'Mazda3', 'category': 'Sedan', 'price_per_day': 43.00},
            {'brand': 'Mazda', 'model': 'Mazda6', 'category': 'Sedan', 'price_per_day': 51.00},
            {'brand': 'Mazda', 'model': 'CX-5', 'category': 'SUV', 'price_per_day': 74.00},
            {'brand': 'Mazda', 'model': 'CX-9', 'category': 'SUV', 'price_per_day': 92.00},
            {'brand': 'Subaru', 'model': 'Impreza', 'category': 'Sedan', 'price_per_day': 46.00},
            {'brand': 'Subaru', 'model': 'Legacy', 'category': 'Sedan', 'price_per_day': 53.00},
            {'brand': 'Subaru', 'model': 'Forester', 'category': 'SUV', 'price_per_day': 71.00},
            {'brand': 'Subaru', 'model': 'Outback', 'category': 'Wagon', 'price_per_day': 81.00},
            {'brand': 'Subaru', 'model': 'Crosstrek', 'category': 'Crossover', 'price_per_day': 64.00},
            {'brand': 'Tesla', 'model': 'Model 3', 'category': 'Electric', 'price_per_day': 160.00},
            {'brand': 'Tesla', 'model': 'Model Y', 'category': 'Electric SUV', 'price_per_day': 175.00},
            {'brand': 'Tesla', 'model': 'Model S', 'category': 'Electric', 'price_per_day': 225.00},
            {'brand': 'Tesla', 'model': 'Model X', 'category': 'Electric SUV', 'price_per_day': 240.00},
            {'brand': 'Volvo', 'model': 'S60', 'category': 'Sedan', 'price_per_day': 118.00},
            {'brand': 'Volvo', 'model': 'XC40', 'category': 'SUV', 'price_per_day': 133.00},
        ]

        created_count = 0
        for car_data in car_list:
            car, created = Car.objects.get_or_create(
                brand=car_data['brand'],
                model=car_data['model'],
                defaults={
                    'category': car_data['category'],
                    'price_per_day': car_data['price_per_day'],
                    'availability_status': True,
                }
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {created_count} cars.'))
