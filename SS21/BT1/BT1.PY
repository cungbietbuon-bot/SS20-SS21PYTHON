import logging
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class LoiSoTien(Exception):
    """Lỗi số tiền không hợp lệ"""
    pass

class LoiSoDu(Exception):
    """Lỗi số dư không đủ"""
    pass

class ViMoMo:
    """Quản lý ví MoMo"""

    def __init__(self):
        self.so_du = 0

    def nap_tien(self, so_tien):
        """Nạp tiền vào ví"""

        if so_tien <= 0:
            raise LoiSoTien()

        self.so_du += so_tien

        logging.info(
            f"Deposit successful: +{so_tien} VND. "
            f"Current Balance: {self.so_du}"
        )

    def chuyen_tien(self, sdt, so_tien):
        """Chuyển tiền"""

        if so_tien <= 0:
            raise LoiSoTien()

        if so_tien > self.so_du:
            raise LoiSoDu()

        if so_tien >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{so_tien} VND to {sdt}"
            )

        self.so_du -= so_tien

        logging.info(
            f"Transfer successful: -{so_tien} VND to {sdt}. "
            f"Current Balance: {self.so_du}"
        )

    def xem_so_du(self):
        """Xem số dư"""

        logging.info(
            f"Balance checked. Current Balance: {self.so_du}"
        )

        return self.so_du

def hien_thi_menu():
    print("========== VÍ MOMO GIẢ LẬP ==========")
    print("1.Nạp tiền vào ví")
    print("2.Chuyển tiền")
    print("3.Xem số dư hiện tại")
    print("4.Thoát chương trình")
    print("====================================")

def xu_ly_nap_tien(vi):
    print("=== NẠP TIỀN VÀO VÍ ===")

    while True:
        try:
            so_tien = int(
                input("Nhập số tiền cần nạp: ")
            )

            vi.nap_tien(so_tien)

            print(
                f"Nạp tiền thành công: "
                f"+{so_tien:,} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{vi.so_du:,} VND"
            )

            break

        except ValueError:
            print(
                "Lỗi: Vui lòng nhập số tiền hợp lệ."
            )

            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )

        except LoiSoTien:
            print(
                "Lỗi: Số tiền giao dịch phải lớn hơn 0."
            )

            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {so_tien} VND."
            )


def xu_ly_chuyen_tien(vi):
    print("=== CHUYỂN TIỀN ===")

    try:
        sdt = input(
            "Nhập số điện thoại người nhận: "
        )

        if not re.fullmatch(r"\d{10}", sdt):
            print("Số điện thoại không hợp lệ.")
            return

        so_tien = int(
            input("Nhập số tiền cần chuyển: ")
        )

        vi.chuyen_tien(sdt, so_tien)

        print(
            f"\nChuyển tiền thành công tới "
            f"{sdt}"
        )

        print(
            f"Số tiền đã chuyển: "
            f"{so_tien:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{vi.so_du:,} VND"
        )

    except ValueError:
        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

        logging.error(
            "ValueError: Invalid numeric input for transfer."
        )

    except LoiSoTien:
        print(
            "Lỗi: Số tiền giao dịch phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {so_tien} VND."
        )

    except LoiSoDu:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{vi.so_du:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {so_tien} VND "
            f"with balance {vi.so_du} VND."
        )

def hien_thi_so_du(vi):
    print("=== SỐ DƯ VÍ MOMO ===")

    print(
        f"Số dư hiện tại: "
        f"{vi.xem_so_du():,} VND"
    )

def main():
    vi = ViMoMo()

    while True:
        hien_thi_menu()

        lua_chon = input(
            "Chọn chức năng (1-4): "
        )

        if lua_chon == "1":
            xu_ly_nap_tien(vi)

        elif lua_chon == "2":
            xu_ly_chuyen_tien(vi)

        elif lua_chon == "3":
            hien_thi_so_du(vi)

        elif lua_chon == "4":
            print(
                "Cảm ơn bạn đã sử dụng dịch vụ."
            )

            logging.info("System shutdown")
            break

        else:
            print(
                "Vui lòng nhập từ 1 đến 4."
            )

main()