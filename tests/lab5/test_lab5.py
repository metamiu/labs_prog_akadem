import unittest
import tempfile
import os

from src.lab5.order_processor import validate_address, validate_phone, process_orders
from src.lab5.file_utils import (
    read_orders_from_file,
    write_orders_to_file,
    write_invalid_orders_to_file,
    format_address,
    format_products
)


class TestValidation(unittest.TestCase):
    def test_validate_address_ok(self):
        address = 'Россия. Московская область. Москва. улица Пушкина'
        self.assertTrue(validate_address(address))

    def test_validate_address_empty(self):
        self.assertFalse(validate_address(''))

    def test_validate_address_wrong_parts_count(self):
        address = 'Россия. Москва. Тверская'
        self.assertFalse(validate_address(address))

    def test_validate_address_empty_part(self):
        address = 'Россия. Московская область. . улица Пушкина'
        self.assertFalse(validate_address(address))

    def test_validate_phone_ok(self):
        phone = '+7-912-345-67-89'
        self.assertTrue(validate_phone(phone))

    def test_validate_phone_empty(self):
        self.assertFalse(validate_phone(''))

    def test_validate_phone_wrong_length(self):
        phone = '+7-912-345-67-8'
        self.assertFalse(validate_phone(phone))

    def test_validate_phone_wrong_dash_position(self):
        phone = '+7_912-345-67-89'
        self.assertFalse(validate_phone(phone))

    def test_validate_phone_has_letter(self):
        phone = '+7-912-34A-67-89'
        self.assertFalse(validate_phone(phone))


class TestFormatting(unittest.TestCase):
    def test_format_address_ok(self):
        address = 'Россия. Московская область. Москва. улица Пушкина'
        self.assertEqual(format_address(address), 'Московская область. Москва. улица Пушкина')

    def test_format_address_short(self):
        address = 'Россия. Москва'
        self.assertEqual(format_address(address), 'Россия. Москва')

    def test_format_products_counts(self):
        products = 'Яблоко, Банан, Яблоко, Груша, Банан'
        self.assertEqual(format_products(products), 'Яблоко x2, Банан x2, Груша')

    def test_format_products_spaces(self):
        products = '  Сыр  ,  Сыр,Колбаса  ,  Колбаса '
        self.assertEqual(format_products(products), 'Сыр x2, Колбаса x2')


class TestProcessOrders(unittest.TestCase):
    def test_process_orders_sorting_and_invalid(self):
        orders = []

        orders.append((
            '40001',
            'Вода, Вода',
            'Иванов Иван',
            'Российская Федерация. Татарстан. Казань. Баумана',
            '+7-111-222-33-44',
            'LOW'
        ))


        orders.append((
            '40002',
            'Хлеб, Хлеб, Масло',
            'Петров Петр',
            'Россия. Московская область. Москва. Тверская',
            '+7-999-888-77-66',
            'LOW'
        ))
        orders.append((
            '40003',
            'Сок',
            'Сидорова Анна',
            'Россия. Московская область. Москва. Арбат',
            '+7-000-111-22-33',
            'MAX'
        ))

        orders.append((
            '40004',
            'Чай, Кофе',
            'Смирнов Олег',
            'Германия. Бавария. Мюнхен. Мариенплац',
            '+4-123-456-78-90',
            'MIDDLE'
        ))
        orders.append((
            '40005',
            'Яблоко',
            'Фомина Мария',
            'Франция. Иль-де-Франс. Париж. Риволи',
            '+3-214-020-50-50',
            'MAX'
        ))

        orders.append((
            '49999',
            'Сыр',
            'Николаев Николай',
            '',
            '',
            'MAX'
        ))

        orders.append((
            '49998',
            'Молоко',
            'Кузнецов Илья',
            'Россия. Московская область. Москва. Пушкина',
            '+7-111-22-33-44',
            'MIDDLE'
        ))

        valid_orders, invalid_orders = process_orders(orders)

        valid_numbers = []
        i = 0
        while i < len(valid_orders):
            valid_numbers.append(valid_orders[i][0])
            i = i + 1

        expected_numbers = [
            '40001', 
            '40003',  
            '40002',  
            '40004', 
            '40005'   
        ]
        self.assertEqual(valid_numbers, expected_numbers)

        expected_invalid = [
            '49999;1;no data',
            '49999;2;no data',
            '49998;2;+7-111-22-33-44'
        ]
        self.assertEqual(invalid_orders, expected_invalid)


class TestFileIO(unittest.TestCase):
    def test_read_orders_from_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'orders.txt')

            text = ''
            text += '11111;Сыр, Сыр;Иванов Иван;Россия. Москва. Москва. Тверская;+7-912-345-67-89;MAX\n'
            text += '22222;Хлеб;Петров Петр;Россия. МО. Москва. Арбат;+7-000-111-22-33;LOW\n'

            f = open(path, 'w', encoding='utf-8')
            f.write(text)
            f.close()

            orders = read_orders_from_file(path)
            self.assertEqual(len(orders), 2)
            self.assertEqual(orders[0][0], '11111')
            self.assertEqual(orders[1][0], '22222')

    def test_write_orders_to_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'out.txt')

            orders = []
            orders.append((
                '11111',
                'Сыр, Сыр, Колбаса',
                'Иванов Иван',
                'Россия. Москва. Москва. Тверская',
                '+7-912-345-67-89',
                'MAX'
            ))

            write_orders_to_file(orders, path)

            f = open(path, 'r', encoding='utf-8')
            text = f.read()
            f.close()

            expected = '11111;Сыр x2, Колбаса;Иванов Иван;Москва. Москва. Тверская;+7-912-345-67-89;MAX\n'
            self.assertEqual(text, expected)

    def test_write_invalid_orders_to_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'bad.txt')

            invalid = []
            invalid.append('12345;1;no data')
            invalid.append('12345;2;+7-000-000-00')

            write_invalid_orders_to_file(invalid, path)

            f = open(path, 'r', encoding='utf-8')
            text = f.read()
            f.close()

            expected = '12345;1;no data\n12345;2;+7-000-000-00\n'
            self.assertEqual(text, expected)


if __name__ == '__main__':
    unittest.main()
