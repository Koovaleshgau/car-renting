import os
import io
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from rental.models import Car
from PIL import Image, ImageDraw, ImageFont


BRAND_COLORS = {
    'Toyota':        ('#EB0A1E', '#FFFFFF'),
    'Honda':         ('#CC0000', '#FFFFFF'),
    'Hyundai':       ('#002C5F', '#FFFFFF'),
    'Ford':          ('#003178', '#FFFFFF'),
    'Chevrolet':     ('#D4AF37', '#1A1A1A'),
    'BMW':           ('#1C69D4', '#FFFFFF'),
    'Mercedes-Benz': ('#222222', '#FFFFFF'),
    'Nissan':        ('#C3002F', '#FFFFFF'),
    'Kia':           ('#BB162B', '#FFFFFF'),
    'Mazda':         ('#910021', '#FFFFFF'),
    'Subaru':         ('#0033A0', '#FFFFFF'),
    'Tesla':         ('#CC0000', '#FFFFFF'),
    'Volvo':         ('#003057', '#FFFFFF'),
}

CATEGORY_ICON = {
    'Sedan':       '🚗',
    'SUV':         '🚙',
    'Hatchback':   '🚗',
    'Hybrid':      '⚡',
    'Sports':      '🏎️',
    'Crossover':   '🚙',
    'Electric':    '⚡',
    'Electric SUV':'⚡',
    'Wagon':       '🚗',
}


def make_car_image(brand, model, category, price_per_day):
    W, H = 640, 360
    primary, text_color = BRAND_COLORS.get(brand, ('#2c3e50', '#FFFFFF'))

    def hex_to_rgb(h):
        h = h.lstrip('#')
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    primary_rgb = hex_to_rgb(primary)
    text_rgb = hex_to_rgb(text_color)

    img = Image.new('RGB', (W, H), primary_rgb)
    draw = ImageDraw.Draw(img)

    dark_factor = 0.6
    dark_rgb = tuple(int(c * dark_factor) for c in primary_rgb)
    for y in range(H):
        t = y / H
        r = int(primary_rgb[0] * (1 - t) + dark_rgb[0] * t)
        g = int(primary_rgb[1] * (1 - t) + dark_rgb[1] * t)
        b = int(primary_rgb[2] * (1 - t) + dark_rgb[2] * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    accent_rgb = tuple(min(255, int(c * 1.4)) for c in primary_rgb)
    draw.rectangle([0, 0, W, 6], fill=accent_rgb)
    draw.rectangle([0, H - 6, W, H], fill=accent_rgb)

    try:
        font_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 62)
        font_medium = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 38)
        font_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 28)
        font_price = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    except Exception:
        font_large = font_medium = font_small = font_price = ImageFont.load_default()

    alpha_overlay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(alpha_overlay)
    overlay_draw.rectangle([30, 20, W - 30, H - 20], fill=(255, 255, 255, 18))
    img = img.convert('RGBA')
    img = Image.alpha_composite(img, alpha_overlay).convert('RGB')
    draw = ImageDraw.Draw(img)

    brand_bbox = draw.textbbox((0, 0), brand, font=font_large)
    brand_w = brand_bbox[2] - brand_bbox[0]
    draw.text(((W - brand_w) // 2, 60), brand, font=font_large, fill=text_rgb)

    model_bbox = draw.textbbox((0, 0), model, font=font_medium)
    model_w = model_bbox[2] - model_bbox[0]
    draw.text(((W - model_w) // 2, 148), model, font=font_medium, fill=text_rgb)

    div_color = tuple(min(255, c + 60) for c in hex_to_rgb(primary))
    draw.rectangle([(W // 2 - 60, 205), (W // 2 + 60, 207)], fill=div_color)

    icon = CATEGORY_ICON.get(category, '🚗')
    cat_text = f"{category}"
    cat_bbox = draw.textbbox((0, 0), cat_text, font=font_small)
    cat_w = cat_bbox[2] - cat_bbox[0]

    semi = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    semi_draw = ImageDraw.Draw(semi)
    semi_draw.rectangle([(W // 2 - cat_w // 2 - 20, 222), (W // 2 + cat_w // 2 + 20, 258)],
                        fill=(255, 255, 255, 40))
    img = img.convert('RGBA')
    img = Image.alpha_composite(img, semi).convert('RGB')
    draw = ImageDraw.Draw(img)

    draw.text(((W - cat_w) // 2, 225), cat_text, font=font_small, fill=text_rgb)

    price_text = f"${price_per_day:.0f} / day"
    price_bbox = draw.textbbox((0, 0), price_text, font=font_price)
    price_w = price_bbox[2] - price_bbox[0]
    draw.text(((W - price_w) // 2, 288), price_text, font=font_price, fill=text_rgb)

    buf = io.BytesIO()
    img.save(buf, format='JPEG', quality=90)
    return buf.getvalue()


class Command(BaseCommand):
    help = 'Generate and assign styled car images for all cars in the database.'

    def handle(self, *args, **options):
        cars = Car.objects.all()
        success = 0

        for car in cars:
            filename = (
                f"{car.brand.lower().replace(' ', '_').replace('-', '').replace('/', '')}"
                f"_{car.model.lower().replace(' ', '_').replace('-', '').replace('/', '').replace(' ', '')}.jpg"
            )

            try:
                image_data = make_car_image(car.brand, car.model, car.category, float(car.price_per_day))
                car.image.save(filename, ContentFile(image_data), save=True)
                self.stdout.write(self.style.SUCCESS(f'  ✓ {car.brand} {car.model}'))
                success += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  ✗ {car.brand} {car.model}: {e}'))

        self.stdout.write(self.style.SUCCESS(f'\nDone: {success}/{cars.count()} images generated.'))
