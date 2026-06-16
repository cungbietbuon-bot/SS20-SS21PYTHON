import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []

class ItemNotFoundError(Exception):
    """Mã đồ uống không tồn tại"""
    pass


class InvalidQuantityError(Exception):
    """Số lượng không hợp lệ"""
    pass

def show_menu():
    """Hiển thị thực đơn"""

    print("=== THỰC ĐƠN HIGHLANDS COFFEE ===")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - {item['name']} - "
            f"{item['price']:,} VNĐ"
        )

def add_to_order():
    """Thêm món vào giỏ"""

    try:
        print("\n--- THÊM MÓN VÀO GIỎ ---")

        drink_code = input(
            "Nhập mã đồ uống: "
        ).strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError()

        quantity = int(
            input("Nhập số lượng: ")
        )

        if quantity <= 0:
            raise InvalidQuantityError()

        current_order.append({
            "code": drink_code,
            "quantity": quantity
        })

        logging.info(
            f"Added {quantity} of "
            f"{drink_code} to order"
        )

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[drink_code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng là một số nguyên!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            f"ItemNotFoundError - Code: "
            f"{drink_code}"
        )

    except InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")

        logging.warning(
            f"InvalidQuantityError - "
            f"Quantity: {quantity}"
        )

def calculate_total(order):
    """Tính tổng tiền"""

    total = 0

    for item in order:
        price = DRINK_MENU[
            item["code"]
        ]["price"]

        total += (
            price * item["quantity"]
        )

    return total

def view_order():
    """Xem giỏ hàng"""
    if len(current_order) == 0:
        print(
            "Giỏ hàng trống, vui lòng "
            "chọn món (Chức năng 2)."
        )
        return

    print("=== GIỎ HÀNG HIỆN TẠI ===")

    print(
        "Mã SP | Tên đồ uống | "
        "Đơn giá | SL | Thành tiền"
    )

    print("-" * 60)

    for item in current_order:
        code = item["code"]

        name = DRINK_MENU[code]["name"]

        price = DRINK_MENU[code]["price"]

        qty = item["quantity"]

        money = price * qty

        print(
            f"{code} | {name} | "
            f"{price:,} | {qty} | "
            f"{money:,} VNĐ"
        )

    print("-" * 60)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{calculate_total(current_order):,} VNĐ"
    )

def checkout():
    """Thanh toán"""
    if len(current_order) == 0:
        print(
            "Giỏ hàng trống, vui lòng "
            "chọn món (Chức năng 2)."
        )
        return

    total = calculate_total(
        current_order
    )

    print("=== THANH TOÁN ===")

    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    choice = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).lower()

    if choice == "y":
        current_order.clear()

        print(
            "Thanh toán thành công."
        )

        print(
            "Giỏ hàng đã được làm trống."
        )

        logging.info(
            "Checkout successful"
        )

    elif choice == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )

def display_menu():
    """Menu chính"""
    print("========== HIGHLANDS MINI POS ==========")
    print("1.Xem thực đơn")
    print("2.Thêm món vào giỏ")
    print("3.Xem giỏ hàng & Tính tổng tiền")
    print("4.Thanh toán & Xóa giỏ hàng")
    print("5.Thoát ca làm việc")
    print("========================================")

def main():
    """Chương trình chính"""
    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            show_menu()

        elif choice == "2":
            add_to_order()

        elif choice == "3":
            view_order()

        elif choice == "4":
            checkout()

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        else:
            print(
                "Vui lòng chọn từ 1 đến 5."
            )

main()