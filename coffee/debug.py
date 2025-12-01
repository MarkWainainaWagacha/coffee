from customer import Customer
from coffee import Coffee

# create some customers and coffees
alice = Customer("Alice")
bob = Customer("Bob")

latte = Coffee("Latte")
espresso = Coffee("Espresso")

# create orders
alice.create_order(latte, 5.0)
alice.create_order(espresso, 3.5)
bob.create_order(latte, 6.0)
bob.create_order(latte, 4.5)

# check relationships
print(f"Alice's coffees: {[c.name for c in alice.coffees()]}")
print(f"Latte customers: {[c.name for c in latte.customers()]}")
print(f"Latte average price: {latte.average_price():.2f}")
print(f"Most aficionado for Latte: {Customer.most_aficionado(latte).name}")
