#Câu 1: Vi phạm tính Đóng gói (Encapsulation) trong OOP
#Câu 2: Đổi thành: self.__total_amount

class CoffeeOrder:
    vat_rate = 0.1

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount + self.__total_amount * CoffeeOrder.vat_rate

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")
order_table1.add_item(50000)
order_table2.add_item(30000)

print(f"Tổng tiền bàn 1: {order_table1.total_amount}")
print(f"Tổng tiền bàn 2: {order_table2.total_amount}")

try:
    order_table1.total_amount = 0
except:
    print("Không thể sửa trực tiếp total_amount")

CoffeeOrder.update_vat_rate(0.08)

print(f"\nVAT bàn 1: {order_table1.vat_rate}")
print(f"VAT bàn 2: {order_table2.vat_rate}")
print(f"\nTiền bàn 1 sau VAT: {order_table1.calculate_final_bill()}")
print(f"Tiền bàn 2 sau VAT: {order_table2.calculate_final_bill()}")