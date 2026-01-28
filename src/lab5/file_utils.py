def read_orders_from_file(filename):
    orders = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split(';')
            if len(parts) == 6:
                order_number = parts[0]
                products = parts[1]
                customer_name = parts[2]
                address = parts[3]
                phone = parts[4]
                priority = parts[5]
                orders.append((order_number, products, customer_name, address, phone, priority))
    return orders


def format_address(address):
    parts = address.split('.')

    if len(parts) < 4:
        return address.strip()

    region = parts[1].strip()
    city = parts[2].strip()
    street = parts[3].strip()

    result = region + '. ' + city + '. ' + street
    return result


def format_products(products_str):
    items = products_str.split(',')

    names = []
    counts = []

    i = 0
    while i < len(items):
        name = items[i].strip()
        if name != '':
            found = False
            j = 0
            while j < len(names):
                if names[j] == name:
                    counts[j] = counts[j] + 1
                    found = True
                    break
                j = j + 1

            if not found:
                names.append(name)
                counts.append(1)

        i = i + 1

    result = ''
    i = 0
    while i < len(names):
        if i > 0:
            result = result + ', '

        result = result + names[i]

        if counts[i] > 1:
            result = result + ' x' + str(counts[i])

        i = i + 1

    return result


def write_orders_to_file(orders, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        for order in orders:
            order_number, products, customer_name, address, phone, priority = order

            products_out = format_products(products)
            address_out = format_address(address)

            line = order_number + ';' + products_out + ';' + customer_name + ';' + address_out + ';' + phone + ';' + priority + '\n'
            file.write(line)


def write_invalid_orders_to_file(invalid_orders, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        for error in invalid_orders:
            file.write(error + '\n')
