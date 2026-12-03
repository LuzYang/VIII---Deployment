import pytest
from shopping_cart import ShoppingCart


# 使用 fixture 在每个测试前自动创建一个干净的购物车实例
@pytest.fixture
def cart():
    return ShoppingCart()


# 1. 测试正常添加与总价计算
def test_calculate_total_normal(cart):
    cart.add_item("Apple", 5.0, 2)
    cart.add_item("Milk", 3.5, 1)
    assert cart.calculate_total() == 13.5


# 2. 参数化测试：一次性测试多种折扣码
@pytest.mark.parametrize(
    "code, expected",
    [
        (None, 100.0),  # 无折扣
        ("SAVE10", 90.0),  # 9折
        ("HALF", 50.0),  # 5折
    ],
)
def test_discounts(cart, code, expected):
    cart.add_item("Keyboard", 100.0, 1)
    assert cart.calculate_total(discount_code=code) == expected


# 3. 边界条件测试：空购物车
def test_empty_cart(cart):
    assert cart.calculate_total() == 0.0


# 4. 异常情况测试：非法输入应抛出 ValueError
def test_invalid_inputs(cart):
    # 测试负价格
    with pytest.raises(ValueError, match="价格不能为负数"):
        cart.add_item("Book", -10.0, 1)

    # 测试无效折扣码
    cart.add_item("Book", 20.0, 1)
    with pytest.raises(ValueError, match="无效的折扣码"):
        cart.calculate_total(discount_code="INVALID_CODE")
