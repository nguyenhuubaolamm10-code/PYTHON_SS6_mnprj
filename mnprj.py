lua_chon = -1

sl_laptop = 0
sl_phone = 0
sl_tablet = 0

while True:

    print()
    print(
        "--- MENU ----\n"
        "1. Xem báo cáo tồn kho\n"
        "2. Nhập kho\n"
        "3. Xuất kho\n"
        "4. Cảnh báo hàng tồn kho thấp\n"
        "5. Thoát chương trình\n"
    )

    lua_chon = int(input("Nhập lựa chọn của bạn : "))

    if lua_chon == 5 or lua_chon == 0:
        break

    elif lua_chon == 1:

        print(f"Tồn kho : {sl_laptop} laptop")
        print("Sơ đồ laptop :", "*" * sl_laptop)

        print(f"Tồn kho : {sl_phone} phone")
        print("Sơ đồ phone :", "*" * sl_phone)

        print(f"Tồn kho : {sl_tablet} tablet")
        print("Sơ đồ tablet :", "*" * sl_tablet)

    elif lua_chon == 2:

        loai = int(input(
            "-- BẠN MUỐN NHẬP LOẠI NÀO --\n"
            "1 : Laptop\n"
            "2 : Phone\n"
            "3 : Tablet\n"
            "Nhập lựa chọn của bạn : "
        ))

        while loai < 1 or loai > 3:
            print("Lựa chọn không hợp lệ !")
            loai = int(input("Nhập lại : "))

        sl = int(input("Nhập số lượng sản phẩm : "))

        while sl < 0:
            print("Số lượng bạn nhập không hợp lệ !")
            sl = int(input("Nhập lại : "))

        if loai == 1:
            sl_laptop += sl
        elif loai == 2:
            sl_phone += sl
        else:
            sl_tablet += sl

    elif lua_chon == 3:

        loai = int(input(
            "-- BẠN MUỐN XUẤT LOẠI NÀO --\n"
            "1 : Laptop\n"
            "2 : Phone\n"
            "3 : Tablet\n"
            "Nhập lựa chọn của bạn : "
        ))

        while loai < 1 or loai > 3:
            print("Lựa chọn không hợp lệ !")
            loai = int(input("Nhập lại : "))

        sl = int(input("Nhập số lượng sản phẩm : "))

        while sl < 0:
            print("Số lượng không hợp lệ !")
            sl = int(input("Nhập lại : "))

        if loai == 1:
            if sl > sl_laptop:
                print("Số lượng không đủ để xuất ra")
            else:
                sl_laptop -= sl
                print(f"{sl} laptop đã được xuất ra")

        elif loai == 2:
            if sl > sl_phone:
                print("Số lượng không đủ để xuất ra")
            else:
                sl_phone -= sl
                print(f"{sl} phone đã được xuất ra")

        else:
            if sl > sl_tablet:
                print("Số lượng không đủ để xuất ra")
            else:
                sl_tablet -= sl
                print(f"{sl} tablet đã được xuất ra")

    elif lua_chon == 4:

        if sl_laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết ({sl_laptop})")

        if sl_phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết ({sl_phone})")

        if sl_tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết ({sl_tablet})")

    else:
        print("Lựa chọn của bạn không hợp lệ ! Vui lòng nhập lại")

print("--- KẾT THÚC CHƯƠNG TRÌNH ---")