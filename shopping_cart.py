class ShoppingCart:

    def __init__(self):
        self.items = []

    def add_item(self, name: str, price: float, quantity: int = 1):
        if price < 0:
            raise ValueError("价格不能为负数")
        if quantity <= 0:
            raise ValueError("数量必须大于0")
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def calculate_total(self, discount_code: str = None) -> float:
        subtotal = sum(item["price"] * item["quantity"] for item in self.items)

        # 折扣逻辑
        if discount_code == "SAVE10":
            subtotal *= 0.9  # 9折
        elif discount_code == "HALF":
            subtotal *= 0.5  # 5折
        elif discount_code is not None:
            raise ValueError("无效的折扣码")

        return round(subtotal, 2)
