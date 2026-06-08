import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {code:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for product in product_list:
        try:
            code, name, price, rating = product.split("-")

            data = {
                "code": code,
                "name": name,
                "price": f"{int(price):,}",
                "rating": rating
            }

            print(template.format_map(data))

        except (ValueError, IndexError):
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")


def product_key(product):
    try:
        data = product.split("-")

        if len(data) != 4:
            return (999999, 999999)

        price = data[2]
        rating = data[3]

        if not price.isdigit():
            return (999999, 999999)

        return (-float(rating), int(price))

    except:
        return (999999, 999999)


def sort_products():
    product_list.sort(key=product_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công!")

    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product}")


def calculate_total_value():
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        try:
            data = product.split("-")

            if len(data) != 4:
                continue

            if data[2].isdigit():
                prices.append(int(data[2]))

        except:
            continue

    total = functools.reduce(lambda a, b: a + b, prices, 0)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def main():
    while True:
        print("""
                 E-COMMERCE ANALYTICS 
                1. Hiển thị tem nhãn sản phẩm
                2. Sắp xếp sản phẩm thông minh
                3. Tính tổng giá trị kho hàng
                4. Đóng hệ thống
""")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_labels()

        elif choice == "2":
            sort_products()

        elif choice == "3":
            calculate_total_value()

        elif choice == "4":
            print("Đóng hệ thống. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()