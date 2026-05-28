Unitprice = int(input("nhập đơn giá: "))
Quantity = int(input("nhập số lượng: "))
total_amount = Unitprice*Quantity
print("số tiền cuối cùng khách phải thanh toán là: ", total_amount)

if total_amount >= 1000000:
    total_amount = total_amount * 0.90
    print("Tổng tiền đã được giảm giá", total_amount)
else: 
    print("Số tiền không được giảm giá là", total_amount)