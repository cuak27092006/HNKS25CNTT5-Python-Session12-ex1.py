cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:

    print("+===========================================+")
    print("|       SHOPEE CART MANAGEMENT SYSTEM       |")
    print("+===========================================+")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("+===========================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:

        case "1":
            total_number = 0
            total_money = 0
            if len(cart_items) == 0:
                print("Giỏ hàng rỗng!")
            else:
                print("\n---Xem chi tiết giỏ hàng---")
                for item in cart_items:
                    print(f'{item["id"]} - {item["name"]} - SL: {item["number"]} - Giá: {item["price"]:,} - Thành tiền: {item["number"]*item["price"]:,}')

                    total_number += item["number"]
                    total_money += item["number"] * item["price"]

                print("=> Tổng số lượng : ", total_number)
                print("=> Tổng tiền : ", format(total_money, ","), "đ")

        case "2":
            product_id = input("Nhập mã sản phẩm: ")

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    found = True
                    print("Mã đã tồn tại!")

                    quantity = input("Nhập số lượng thêm: ")

                    if not quantity.isdigit():
                        print("Dữ liệu Không hợp lệ !")
                        continue

                    quantity = int(quantity)

                    if quantity <= 0:
                        print("Dữ liệu Không hợp lệ !")
                        continue

                    item["number"] += quantity
                    print("Đã cộng dồn số lượng!")
                    break

            if not found:
                product_name = input("Nhập tên sản phẩm: ")
                quantity = input("Nhập số lượng: ")
                price = input("Nhập đơn giá: ")

                if not quantity.isdigit() or not price.isdigit():
                    print("Dữ liệu Không hợp lệ !")
                    continue

                quantity = int(quantity)
                price = int(price)

                if quantity <= 0 or price < 0:
                    print("Dữ liệu Không hợp lệ !")
                    continue

                cart_items.append({"id": product_id,"name": product_name,"number": quantity,"price": price})
                print("Thêm sản phẩm thành công !")

        case "3":
            product_id = input("Nhập mã sản phẩm: ").strip()

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    found = True
                    break

            if not found:
                print("Mã sản phẩm không tồn tại.")
                continue

            new_quantity = input("Nhập số lượng mới: ")

            if not new_quantity.isdigit():
                print("Số lượng Không hợp lệ !")
                continue

            new_quantity = int(new_quantity)

            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0!")
                continue

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] = new_quantity
                    print("Cập nhật thành công")
                    break

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip()

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    cart_items.remove(item)
                    print("Xóa thành công!")
                    found = True
                    break

            if not found:
                print("Mã sản phẩm không tồn tại.")
                continue                    

        case "5":
            print("Thoát Chương Trình")
            break

        case _:
            print("Lựa chọn Không hợp Lệ .")