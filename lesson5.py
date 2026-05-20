print("--- HỆ THỐNG KIỂM TOÁN DOANH THU CA LIÊN TỤC ---")
is_check = "c"
total_revenue = 0
total_bill = 0 
total_big_bill = 0
while is_check.lower() == "c":
    input_bill = int(input(f"Khách hàng {total_bill + 1} - Nhập giá trị hóa đơn: "))
    total_revenue += input_bill
    total_bill += 1
    if input_bill >= 1000000:
        total_big_bill += 1
    is_check = input("Có muốn tiếp không? (C/K): ")
if total_big_bill > 0:
    large_invoice_percentage = (total_big_bill / total_bill) * 100
else:
    large_invoice_percentage = 0
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bill} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VNĐ.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {total_big_bill} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {large_invoice_percentage}% trên tổng số đơn hàng.")