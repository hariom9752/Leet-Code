class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0

        # Store product ID -> price
        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.count += 1

        total = 0

        # Calculate subtotal
        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        # Apply discount to every nth customer
        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total