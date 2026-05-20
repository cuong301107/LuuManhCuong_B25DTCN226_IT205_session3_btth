while True:
    so_nv = int(input("Nhập số lượng nhân viên: "))

    for i in range(so_nv):
        print(f"\nNhân viên {i+1}")
        ten = input("Tên nhân viên: ")
        so_ngay = int(input("Số ngày đi làm: "))

        # render
        print("\nThông tin nhân viên:")
        print(f"Tên: {ten}")
        print(f"Số ngày đi làm: {so_ngay}")

        if so_ngay < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    # y/n
    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ")
    if tiep_tuc != 'y':
        print("Chương trình kết thúc.")
        break
