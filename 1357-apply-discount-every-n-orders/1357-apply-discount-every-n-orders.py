class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.order = 0
        self.discount = discount
        self.d = {}
        for pid,p in zip(products,prices):
            self.d[pid] = p

    def getBill(self, product: list[int], amount: list[int]) -> float:
        ret = 0.0
        for pid,cnt in zip(product,amount):
            tot = self.d[pid]*cnt
            ret += tot
        if self.n == self.order+1:
            ret = ret*(100-self.discount)/100
            self.order = 0
        else:
            self.order += 1
        return ret
            
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)