class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.count += 1

        bill = 0
        for p, a in zip(product, amount):
            bill += self.price_map[p] * a

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100.0

        return float(bill)