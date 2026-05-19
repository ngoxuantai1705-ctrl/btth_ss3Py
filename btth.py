import sys

# Bien kiem soat chuong trinh
program_active = True

# Vong lap chinh
while program_active:

    # Kiem tra so luong nhan vien hop le
    valid_staff_count = False
    number_staff = 0

    while not valid_staff_count:
        try:
            number_staff = int(input("Nhap so luong nhan vien: "))

            if number_staff <= 0:
                print("So luong nhan vien phai lon hon 0!")
            else:
                valid_staff_count = True

        except ValueError:
            print("Vui long nhap dung kieu du lieu!")

    # Bien dem nhan vien
    current_staff = 1

    # Vong lap nhap thong tin tung nhan vien
    while current_staff <= number_staff:

        print(f"\nNhan vien {current_staff}")

        # Nhap ten nhan vien
        name_staff = input("Ten nhan vien: ")

        # Kiem tra so ngay di lam hop le
        valid_days = False
        days_worked = 0

        while not valid_days:
            try:
                days_worked = int(input("So ngay di lam: "))

                if days_worked >= 0:
                    valid_days = True
                else:
                    print("[LOI] So ngay di lam khong the am!")

            except ValueError:
                print("[LOI] Vui long nhap so nguyen hop le.")

        # In thong tin nhan vien
        print("Thong tin nhan vien:")
        print(f"Ten: {name_staff}")
        print(f"So ngay di lam: {days_worked}")

        # Danh gia chuyen can
        if days_worked < 20:
            print("Can cai thien chuyen can")
        else:
            print("Nhan vien chuyen can tot")

        # Tang bien dem
        current_staff += 1

    print("")

    # Kiem tra lua chon tiep tuc
    valid_choice = False

    while not valid_choice:

        user_input = input("Tiep tuc chuong trinh? (y/n): ").strip().lower()

        if user_input == "y":
            valid_choice = True

        elif user_input == "n":
            valid_choice = True
            program_active = False
            print("Chuong trinh ket thuc")

        else:
            print("Vui long nhap y hoac n")

    print("")