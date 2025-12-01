from order import Order


class Customer:
    all = []

    def __init__(self, name):
        self.name = name
        Customer.all.append(self)

    # --- name property ---
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string.")
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    # --- relationship methods ---
    def orders(self):
        return [order for order in Order.all if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    # --- create_order ---
    def create_order(self, coffee, price):
        from coffee import Coffee
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance.")
        return Order(self, coffee, price)

    # --- class method: most aficionado ---
    @classmethod
    def most_aficionado(cls, coffee):
        from coffee import Coffee
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance.")

        # find all orders for this coffee
        relevant_orders = [order for order in Order.all if order.coffee == coffee]
        if not relevant_orders:
            return None

        # calculate total spent per customer
        spending = {}
        for order in relevant_orders:
            spending[order.customer] = spending.get(order.customer, 0) + order.price

        # return customer with highest spend
        return max(spending, key=spending.get)
