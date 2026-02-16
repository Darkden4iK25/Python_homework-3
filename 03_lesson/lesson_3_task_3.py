from my_addres import Address
from mailing import Mailing

to_addr = Address("123456", "Москва", "Ленина", "10", "5")
from_addr = Address("654321", "Санкт-Петербург", "Невский", "25", "12")

mail = Mailing(to_address=to_addr,
               from_address=from_addr,
               cost=350.50,
               track="XYZ123456789")

print(f"Отправление {mail.track} из "
      f"{mail.from_address.index}, {mail.from_address.city}, "
      f"{mail.from_address.street}, {mail.from_address.house} - "
      f"{mail.from_address.apartment} в "
      f"{mail.to_address.index}, {mail.to_address.city}, "
      f"{mail.to_address.street}, {mail.to_address.house} - "
      f"{mail.to_address.apartment}. Стоимость {mail.cost} рублей.")