from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 14", "+79161234567"),
    Smartphone("Samsung", "Galaxy S23", "+79261239876"),
    Smartphone("Xiaomi", "Redmi Note 12", "+79361231234"),
    Smartphone("Google", "Pixel 7", "+79461230987"),
    Smartphone("OnePlus", "11", "+79561234565"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")