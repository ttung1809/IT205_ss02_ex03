# ============================================================
# BÀI: SỰ CỐ KIỂM TRA ĐIỀU KIỆN HIẾN MÁU
# ============================================================

# ------------------------------------------------------------
# (1) PHÂN TÍCH LỖI
# ------------------------------------------------------------

# Quy định y khoa:
# Một người chỉ ĐỦ ĐIỀU KIỆN hiến máu khi thỏa mãn ĐỒNG THỜI:
# - Tuổi >= 18
# - Cân nặng >= 50kg

# Legacy code bị sai logic thường có dạng:
#
# if donor_age >= 18 or donor_weight >= 50:
#     print("ĐỦ ĐIỀU KIỆN")
# else:
#     print("KHÔNG ĐỦ ĐIỀU KIỆN")
#
# LỖI SAI:
# Toán tử logic "or" bị sử dụng sai.
#
# "or" nghĩa là CHỈ CẦN MỘT điều kiện đúng thì cả biểu thức đúng.
# Vì vậy:
# donor_age = 16
# donor_weight = 55
#
# Kiểm tra:
# donor_age >= 18      -> 16 >= 18  -> False
# donor_weight >= 50   -> 55 >= 50  -> True
#
# False or True -> True
#
# Do đó hệ thống in sai: "ĐỦ ĐIỀU KIỆN"
#
# Trong khi yêu cầu đúng là phải dùng "and".
#
# "and" nghĩa là TẤT CẢ điều kiện phải đúng thì biểu thức mới đúng.
#
# donor_age >= 18 and donor_weight >= 50
#
# Với donor_age = 16, donor_weight = 55:
# False and True -> False
#
# Kết quả đúng phải là: "KHÔNG ĐỦ ĐIỀU KIỆN"


# ------------------------------------------------------------
# (2) CODE SỬA ĐÚNG
# ------------------------------------------------------------

donor_age = int(input("Nhập tuổi người hiến máu: "))
donor_weight = float(input("Nhập cân nặng người hiến máu: "))

print("\n===== KẾT QUẢ KIỂM TRA HIẾN MÁU =====")
print("Tuổi:", donor_age)
print("Cân nặng:", donor_weight, "kg")

# Điều kiện đúng: phải thỏa mãn đồng thời cả hai tiêu chí
if donor_age >= 18 and donor_weight >= 50:
    print("Kết luận: ĐỦ ĐIỀU KIỆN")
    print("Lý do: Người hiến máu đủ từ 18 tuổi trở lên và cân nặng từ 50kg trở lên.")
else:
    print("Kết luận: KHÔNG ĐỦ ĐIỀU KIỆN")

    # Nêu rõ lý do không đủ điều kiện
    if donor_age < 18 and donor_weight < 50:
        print("Lý do: Chưa đủ 18 tuổi và cân nặng dưới 50kg.")
    elif donor_age < 18:
        print("Lý do: Chưa đủ 18 tuổi.")
    elif donor_weight < 50:
        print("Lý do: Cân nặng dưới 50kg.")


# ------------------------------------------------------------
# TEST CASE MẪU
# ------------------------------------------------------------

# Test 1:
# donor_age = 16
# donor_weight = 55
# Kết quả đúng: KHÔNG ĐỦ ĐIỀU KIỆN
# Lý do: Chưa đủ 18 tuổi.

# Test 2:
# donor_age = 22
# donor_weight = 45
# Kết quả đúng: KHÔNG ĐỦ ĐIỀU KIỆN
# Lý do: Cân nặng dưới 50kg.

# Test 3:
# donor_age = 20
# donor_weight = 60
# Kết quả đúng: ĐỦ ĐIỀU KIỆN

# Test 4:
# donor_age = 15
# donor_weight = 45
# Kết quả đúng: KHÔNG ĐỦ ĐIỀU KIỆN
# Lý do: Chưa đủ 18 tuổi và cân nặng dưới 50kg.