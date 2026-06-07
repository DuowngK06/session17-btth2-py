# Danh sách sản phẩm
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000" 
]


def show_labels(products):
    print("--- DANH SÁCH TEM NHÃN ---")
    for p in products:
        parts = p.split('-')
        if len(parts) < 4:
            print(f"Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu")
            continue
        code, name, price, rating = parts
      
        if price.isdigit():
            price_int = int(price)
            print(f"Mã: {code:<10} | Tên: {name:<20} | Giá: {price_int:,} VND | Rating: {rating}*")
        else:
            print(f"Bỏ qua sản phẩm [{code}] do lỗi giá tiền")


def smart_sort(products):
    def sort_key(p):
        parts = p.split('-')
        if len(parts) < 4:  # thiếu rating
            return (0, 999999999)
        code, name, price, rating = parts
     
        if price.isdigit():
            price_val = int(price)
        else:
            price_val = 999999999
        try:
            rating_val = float(rating)
        except:
            rating_val = 0.0
        return (-rating_val, price_val)

    products.sort(key=sort_key)
    print("--- SẮP XẾP SẢN PHẨM ---")
    for i, p in enumerate(products, 1):
        print(f"{i}. {p}")


def total_value(products):
    total = 0
    for p in products:
        parts = p.split('-')
        if len(parts) >= 3 and parts[2].isdigit():
            total += int(parts[2])
    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def close_system():
    print("Hệ thống đã đóng. Tạm biệt!")


def main():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")
        choice = input("Chọn chức năng (1-4): ")
        if choice == "1":
            show_labels(product_list)
        elif choice == "2":
            smart_sort(product_list)
        elif choice == "3":
            total_value(product_list)
        elif choice == "4":
            close_system()
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
