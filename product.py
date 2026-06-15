
class Product:
    """This class describes a product in a webshop."""
    def __init__(self, name, price=149, count_in_stock=0):
        self.name = name
        self.price = price
        self.count_in_stock = count_in_stock


    def print_availability(self):
        print(self.count_in_stock)

    def print_info(self):
        value = self.__stock_value()
        print(f"{self.name}: {self.price} kr, {self.count_in_stock} i lager. Totala värdet är {value} kr.")

    def __stock_value(self):
        return self.count_in_stock * self.price

    def __str__(self):
        return f"Product: name={self.name}, price={self.price}, stock={self.count_in_stock} i lager."
