from order_processor import process_orders
from file_utils import read_orders_from_file, write_orders_to_file, write_invalid_orders_to_file

def main():
    orders = read_orders_from_file('src/lab5/orders.txt')

    valid_orders, invalid_orders = process_orders(orders)
    
    write_orders_to_file(valid_orders, 'src/lab5/order_country.txt')
    
    write_invalid_orders_to_file(invalid_orders, 'src/lab5/non_valid_orders.txt')

if __name__ == "__main__":
    main()
