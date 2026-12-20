products = [
    {"sku": 201, "name": "Milk", "price": 50},
    {"sku": 202, "name": "Coffee", "price": None},
    {"sku": 203, "name": "Tea", "price": 0},
    {"sku": 204, "name": "Sugar", "price": -20},
    {"sku": 205, "name": "Rice", "price": 100},
    {"sku": 206, "name": "Water", "price": 15},
    {"sku": 207, "name": "Juice", "price": None},
    {"sku": 208, "name": "Bread", "price": -10}
    
]

valid_counter = 0  #counter
invalid_counter = 0 #counter
total_price = 0  #counter

for product in products:
    if product["price"] is None or product["price"] < 0:
        invalid_counter += 1 #Accumulator
        continue
    valid_counter += 1 #Accumulator
    total_price += product["price"] #Accumulator
print("Valid products:",valid_counter )
print("Invalid products:",invalid_counter)
print("Total price:",total_price)     
   
