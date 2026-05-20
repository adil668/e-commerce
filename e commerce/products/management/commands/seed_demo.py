from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone

from products.models import CashbackOffer, Category, Product


class Command(BaseCommand):
    help = "Create demo categories, products and cashback offers for project presentation."

    def handle(self, *args, **options):
        categories = [
            ("Electronics", "Mobiles, laptops and smart gadgets"),
            ("Fashion", "Premium everyday style"),
            ("Home Essentials", "Useful products for modern homes"),
            ("Accessories", "Add-ons and must-have extras"),
        ]
        category_map = {}
        for name, description in categories:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": description, "is_featured": True},
            )
            category.is_featured = True
            category.save()
            category_map[name] = category

        products = [
            ("AeroBook Pro 14", "NovaTech", "Electronics", "A lightweight performance laptop with vivid display and all-day battery.", 74999, 12, 5, 18, "16GB RAM\n512GB SSD\nBacklit keyboard\n1.3kg aluminium body", True, True),
            ("Pulse X Wireless Earbuds", "SoundPulse", "Electronics", "Compact earbuds with deep bass, quick pairing and low-latency mode.", 3999, 25, 8, 60, "40-hour case battery\nENC calling\nIPX5 splash resistance", True, True),
            ("UrbanFlex Hoodie", "ThreadLab", "Fashion", "Soft premium fleece hoodie designed for campus and travel.", 2499, 18, 4, 35, "Cotton blend\nRegular fit\nMachine washable", True, False),
            ("ChefMate Air Fryer", "HomePro", "Home Essentials", "Digital air fryer for quick snacks with less oil and crisp results.", 8999, 20, 6, 14, "4.5L basket\n8 preset modes\nAuto shut-off", True, True),
            ("SwiftCharge Power Bank", "Voltix", "Accessories", "High-capacity fast charging power bank with compact travel design.", 2299, 15, 5, 45, "20000mAh\nUSB-C PD\nDual output", False, True),
            ("VisionMax Smart Watch", "FitNova", "Electronics", "AMOLED smart watch with fitness tracking, calls and premium metal frame.", 6999, 30, 10, 28, "AMOLED display\nBluetooth calling\n7-day battery", True, True),
            ("MetroPack Backpack", "CarryCraft", "Accessories", "Water-resistant laptop backpack with organized compartments.", 1899, 10, 4, 50, "Laptop sleeve\nRain resistant\nUSB cable slot", False, False),
            ("LuxeCotton Bedsheet Set", "HomePro", "Home Essentials", "Breathable cotton bedsheet set with modern minimal patterns.", 1599, 22, 5, 40, "Queen size\n2 pillow covers\nFade resistant", False, True),
        ]
        for name, brand, category_name, description, price, discount, cashback, stock, specs, featured, trending in products:
            Product.objects.update_or_create(
                name=name,
                defaults={
                    "brand": brand,
                    "category": category_map[category_name],
                    "description": description,
                    "price": Decimal(price),
                    "discount_percentage": discount,
                    "cashback_percentage": cashback,
                    "stock_quantity": stock,
                    "specifications": specs,
                    "tags": f"{brand}, {category_name}, premium, deal",
                    "is_featured": featured,
                    "is_trending": trending,
                },
            )

        CashbackOffer.objects.update_or_create(
            title="Super Saver Cashback",
            defaults={
                "description": "Earn extra cashback on selected products during the demo sale.",
                "percentage": 10,
                "minimum_order_value": Decimal("999.00"),
                "valid_until": timezone.now() + timedelta(days=7),
                "is_active": True,
            },
        )
        CashbackOffer.objects.update_or_create(
            title="Student Tech Bonus",
            defaults={
                "description": "Special cashback on electronics and accessories for campus shoppers.",
                "percentage": 8,
                "minimum_order_value": Decimal("1999.00"),
                "valid_until": timezone.now() + timedelta(days=5),
                "is_active": True,
            },
        )
        self.stdout.write(self.style.SUCCESS("Demo ecommerce data created successfully."))
