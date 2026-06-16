import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def show_devices(devices):
    if len(devices) == 0:
        print("Hệ thống chưa có thiết bị.")
        return

    print("DANH SÁCH THIẾT BỊ")
    print("-" * 75)
    print(
        f"{'ID':<6}"
        f"{'Location':<25}"
        f"{'Old':<10}"
        f"{'New':<10}"
        f"{'Status':<10}"
    )

    for device in devices:
        print(
            f"{device['id']:<6}"
            f"{device['location']:<25}"
            f"{device['old_index']:<10}"
            f"{device['new_index']:<10}"
            f"{device['status']:<10}"
        )


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").upper()

    found = None

    for device in devices:
        if device["id"] == device_id:
            found = device
            break

    if found is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    while True:
        try:
            old_index = int(
                input("Nhập chỉ số cũ: ")
            )

            new_index = int(
                input("Nhập chỉ số mới: ")
            )

            if old_index < 0 or new_index < 0:
                print(
                    "Chỉ số phải >= 0."
                )
                continue

            if new_index < old_index:
                print(
                    "ERR-E02: Chỉ số mới "
                    "phải lớn hơn hoặc bằng "
                    "chỉ số cũ."
                )
                continue

            found["old_index"] = old_index
            found["new_index"] = new_index

            print(
                "Cập nhật thành công."
            )

            break

        except ValueError:
            print(
                "Vui lòng nhập số hợp lệ."
            )

def activate_warning(devices):
    device_id = input(
        "Nhập mã thiết bị: "
    ).upper()

    found = None

    for device in devices:
        if device["id"] == device_id:
            found = device
            break

    if found is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    if found["status"] == "Overload":
        print("ERR-E04: Đã quá tải từ trước.")
        return

    usage = (
        found["new_index"]
        - found["old_index"]
    )

    if usage > 5000:
        found["status"] = "Overload"

        logging.warning(
            f"Thiết bị {device_id} "
            f"quá tải."
        )

        print(
            "Đã kích hoạt cảnh báo."
        )
    else:
        print(
            "Thiết bị hoạt động bình thường."
        )

def calculate_energy_financials(devices):
    total_kwh = 0

    for device in devices:
        total_kwh += (
            device["new_index"]
            - device["old_index"]
        )

    total_money = total_kwh * 3000

    discount = 0

    if total_kwh >= 50000:
        discount = 3
        total_money *= 0.97

    return (
        total_kwh,
        discount,
        int(total_money)
    )

def show_financials(devices):
    total_kwh, discount, total_money = (
        calculate_energy_financials(
            devices
        )
    )

    print("BÁO CÁO NĂNG LƯỢNG")
    print(
        f"Tổng điện tiêu thụ: "
        f"{total_kwh:,} kWh"
    )
    print(
        f"Chiết khấu: "
        f"{discount}%"
    )
    print(
        f"Tổng tiền: "
        f"{total_money:,} VND"
    )

def show_menu():
    print("===== ENERGY MANAGEMENT =====")
    print("1.Xem thiết bị")
    print("2.Cập nhật chỉ số")
    print("3.Kích hoạt cảnh báo")
    print("4.Tính chi phí")
    print("5.Thoát")

def main():
    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        try:
            show_menu()

            choice = int(
                input("Chọn chức năng: ")
            )

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_warning(devices)

            elif choice == 4:
                show_financials(devices)

            elif choice == 5:
                print(
                    "Tạm biệt!"
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ."
                )

        except ValueError:
            print(
                "Vui lòng nhập số."
            )

main()