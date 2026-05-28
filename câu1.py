quanlity = int(input("Nhập số lượng tồn kho: "))
if quanlity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif quanlity >=10:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

