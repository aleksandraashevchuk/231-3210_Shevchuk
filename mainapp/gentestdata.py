import random # стандартный модуль для случ чисел
from faker import Faker # библиотека генерирующая реалистичные фейковые данные
from .models import Developer
from django.db import transaction # менеджер транзакций либо все либо ничего

fake = Faker() # создаем генераторая фэйков

def gentestdata(): # функция импортируемая в django shell
    with transaction.atomic(): # все что идет с этого момента одна операция базы
        for i in range(50):
            dev = Developer()
            dev.name = fake.first_name()
            dev.surname = fake.last_name()
            dev.email = fake.unique.email()
            dev.salary = random.randint(40000, 600000)
            dev.birth_date = fake.date_of_birth(minimum_age=18, maximum_age=70)
            dev.save()
        print("OK gentestdata()")

