class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0
        self.prod_price = {}
        for prod, price in zip(products, prices):
            self.prod_price[prod] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = 0
        for prod, amt in zip(product, amount):
            bill += (self.prod_price[prod]*amt)

        if self.count % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)

        return bill



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)