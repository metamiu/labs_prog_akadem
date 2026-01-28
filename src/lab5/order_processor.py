def validate_address(address):
    if not address:
        return False

    parts = address.split('.')
    if len(parts) != 4:
        return False

    for part in parts:
        if part.strip() == '':
            return False

    return True


def validate_phone(phone):
    if not phone:
        return False

    if len(phone) != 16:
        return False

    if phone[0] != '+':
        return False

    dash_positions = [2, 6, 10, 13]
    for pos in dash_positions:
        if phone[pos] != '-':
            return False

    digit_positions = [1, 3, 4, 5, 7, 8, 9, 11, 12, 14, 15]
    for pos in digit_positions:
        if not phone[pos].isdigit():
            return False

    return True


def is_russia(country):
    c = country.strip()
    if c == 'Россия':
        return True
    if c == 'Российская Федерация':
        return True
    return False


def sort_strings_bubble(items):
    n = len(items)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            if items[j] > items[j + 1]:
                tmp = items[j]
                items[j] = items[j + 1]
                items[j + 1] = tmp
            j = j + 1
        i = i + 1


def process_orders(orders):
    valid_orders = []
    invalid_orders = []

    for order in orders:
        order_number, products, customer_name, address, phone, priority = order

        address_ok = validate_address(address)
        phone_ok = validate_phone(phone)

        if not address_ok:
            if address:
                invalid_orders.append(order_number + ';1;' + address)
            else:
                invalid_orders.append(order_number + ';1;no data')

        if not phone_ok:
            if phone:
                invalid_orders.append(order_number + ';2;' + phone)
            else:
                invalid_orders.append(order_number + ';2;no data')

        if address_ok and phone_ok:
            valid_orders.append(order)

    countries = {}

    for order in valid_orders:
        address = order[3]
        country = address.split('.')[0].strip()

        if country not in countries:
            countries[country] = []
        countries[country].append(order)

    priority_order = ['MAX', 'MIDDLE', 'LOW']

    for country in countries:
        country_orders = countries[country]

        sorted_country_orders = []
        p_i = 0
        while p_i < len(priority_order):
            need_priority = priority_order[p_i]

            o_i = 0
            while o_i < len(country_orders):
                if country_orders[o_i][5] == need_priority:
                    sorted_country_orders.append(country_orders[o_i])
                o_i = o_i + 1

            p_i = p_i + 1

        countries[country] = sorted_country_orders

    country_names = []
    for country in countries:
        country_names.append(country)

    sort_strings_bubble(country_names)

    final_country_names = []

    if 'Российская Федерация' in countries:
        final_country_names.append('Российская Федерация')
    if 'Россия' in countries:
        final_country_names.append('Россия')

    i = 0
    while i < len(country_names):
        c = country_names[i]
        if is_russia(c):
            if c not in final_country_names:
                final_country_names.append(c)
        i = i + 1

    i = 0
    while i < len(country_names):
        c = country_names[i]
        if not is_russia(c):
            final_country_names.append(c)
        i = i + 1

    valid_orders_sorted = []
    i = 0
    while i < len(final_country_names):
        c = final_country_names[i]
        orders_list = countries[c]

        j = 0
        while j < len(orders_list):
            valid_orders_sorted.append(orders_list[j])
            j = j + 1

        i = i + 1

    return valid_orders_sorted, invalid_orders
