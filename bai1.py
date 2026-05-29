
cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
chon = ""
while chon != "5":
    chon = input("""SHOPEE CART MANAGEMENT SYSTEM
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa Sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Mời bạn chọn chức năng (1-5):""")
    match chon:
        case "1":
            count = 0
            sum = 0
            print("CHI TIẾT GIỎ HÀNG")
            print("STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiên")
            for i,item in enumerate(cart_items):
                print(i,"|",item[0] ,"|", item[1], "|",item[2], "|" , item[3],"|", item[3]*item[2])
                count += item[2]
                sum += item[3]*item[2]
            print("Tổng số lượng giỏ hàng:",count)
            print("Tổng số tiền giỏ hàng: ", sum)
        case "2":
            id = input("Nhập mã sản phẩm")
            flag = False
            for i,item in enumerate(cart_items) :
                if item[0] == id:
                    print("thấy tại,",i)
                    sl = int(input("Nhập Sl cần thêm:"))
                    lis = [cart_items[i][0],cart_items[i][1],cart_items[i][2] + sl,cart_items[i][3]]
                    cart_items[i] = lis
                    flag = True
                    break
            if not(flag):
                print("Sp mới")
                name_sp = input("Nhập ten sản phầnm: ")
                sl = int(input("Nhập Sl sp mới:"))
                money = int(input("Nhập giá tiền: "))
                lis = [id,name_sp,sl,money]
                cart_items.append(lis)
        case "3":
            id = input("Nhập mã sản phẩm")
            flag = False
            for i, item in enumerate(cart_items):
                if item[0] == id:
                    print("thấy tại,", i)
                    sl = int(input("Nhập Sl cần thêm:"))
                    lis = [cart_items[i][0], cart_items[i][1],sl, cart_items[i][3]]
                    cart_items[i] = lis
                    flag = True
                    break
            if not (flag):
                print("Không tìm thấy")
        case "4":
            id = input("Nhập mã sản phẩm")
            flag = False
            for i, item in enumerate(cart_items):
                if item[0] == id:
                    print("thấy tại,", i)
                    cart_items.pop(i)
                    flag = True
                    break
            if not (flag):
                print("Không tìm thấy")

        case _ :
            print("Nhập sai")