total_defective_goods= 0
while True:
    defective_goods = int(input("Nhập số lượng hàng lỗi (-1 để kết thúc): "))
    if defective_goods == -1:
        break
    total_defective_goods = total_defective_goods + defective_goods
print("Tổng số hàng lỗi thu hồi trong ngày là:", total_defective_goods)

