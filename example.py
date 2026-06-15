from product import Product


lawnmower = Product("Lawnmower", count_in_stock=10)

lawnmower.print_availability()

water_pistol = Product("Super soaker", 500, 3)

lawnmower.print_info()
water_pistol.print_info()

#print(lawnmower.__stock_value())

print(lawnmower)
