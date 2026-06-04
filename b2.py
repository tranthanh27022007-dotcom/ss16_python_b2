# 1. Lỗi tham chiếu List
# new_prescription = old_prescription
# Không tạo List mới.
# Hai biến cùng trỏ đến một vùng nhớ (cùng một List).
# Vì vậy khi thêm phần tử bằng append(),
# List gốc cũng bị thay đổi.

# Để tạo bản sao độc lập:
# Cách 1:
# new_prescription = old_prescription.copy()

# Cách 2:
# new_prescription = old_prescription[:]

# Cách 3:
# new_prescription = list(old_prescription)

# 2. Lỗi sử dụng replace()

# String trong Python là immutable (bất biến),
# nghĩa là không thể thay đổi trực tiếp.

# replace() KHÔNG sửa chuỗi gốc.
# Nó tạo ra một chuỗi mới và trả về chuỗi đó.

# Sai:
# new_prescription[0].replace("Panadol", "Paracetamol")

# Vì kết quả trả về không được lưu lại nên không có tác dụng.

# Đúng:
# new_prescription[0] = new_prescription[0].replace(
#     "Panadol",
#     "Paracetamol"
# )

# Hoặc:
# new_prescription[0] = "Paracetamol"

# List:
# - Mutable (có thể thay đổi)
# - append(), remove(), pop() sẽ sửa trực tiếp List

# String:
# - Immutable (không thể thay đổi)
# - Các hàm như replace(), upper(), lower()
#   luôn trả về chuỗi mới
# - Muốn cập nhật phải gán lại giá trị

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()

    new_prescription[0] = new_prescription[0].replace(
        "Panadol", "Paracetamol"
    )

    new_prescription.append("Oresol")

    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)