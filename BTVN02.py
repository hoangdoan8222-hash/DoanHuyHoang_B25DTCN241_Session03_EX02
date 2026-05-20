donor_age = int(input("Nhập tuổi: "))
donor_weight = int(input("Nhập cân nặng: "))

if donor_age >= 18 and donor_weight >= 50:
    print("ĐỦ ĐIỀU KIỆN")
else:
    print("KHÔNG ĐỦ ĐIỀU KIỆN")

    if donor_age < 18 and donor_weight < 50:
        print("Lý do: Chưa đủ tuổi và cân nặng")
    elif donor_age < 18:
        print("Lý do: Chưa đủ 18 tuổi")
    elif donor_weight < 50:
        print("Lý do: Cân nặng chưa đạt tối thiểu 50kg")