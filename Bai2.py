# luồng thực thi của toán tử or và and
# and sẽ chỉ đúng khi mà giá trị thỏa mãn cả 2 
# or chỉ cần 1 trong 2 điều kiện đúng là sẽ đúng hết toàn bộ
# toán tử trong bài đang sử dụng or nên sai nên sử dụng and vì khi sử dụng or chỉ cần nặng trên 55 cân nhưng chưa đủ 18 tuổi thì hệ thống vẫn sẽ chấp nhận là đúng
print(" --- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Nhập tuổi: "))
donor_weight = float(input("Nhập cân nặng(kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age > 18 and donor_weight > 50:
    print("Kết quả hợp lệ, vui lòng chờ ở phòng chờ để hiến máu")
else:
    if donor_age < 18 and donor_weight > 50:
        print('Kết quả không hợp lệ: Chưa đủ tuổi để hiến máu')
    elif donor_age > 18 and donor_weight < 50:
        print('Kết quả không hợp lệ: Số cân nặng không đạt yêu cầu')