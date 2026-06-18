"""
PHẦN 1: PHÂN TÍCH THIẾT KẾ 
HỆ THỐNG: VIETCOMBANK DIGIBANK SIMULATOR

1. Thiết kế thuộc tính và áp dụng Tính đóng gói (Encapsulation)
- Thuộc tính Private: __account_number, __account_name, và __balance.
  + Lý do: Đây là các thông tin tài chính cốt lõi của khách hàng. Việc sử dụng kỹ thuật Name Mangling (thêm 2 dấu gạch dưới) giúp ẩn giấu dữ liệu hoàn toàn, ngăn chặn các đoạn mã nằm ngoài class BankAccount truy cập hoặc thay đổi trực tiếp (ví dụ: gán đè số dư trái phép).
- Áp dụng @property (Getter) và Setter:
  + Đối với 'balance': Hệ thống chỉ định nghĩa phương thức nhận dữ liệu (@property) và tuyệt đối không cấp quyền ghi (không có setter). Điều này đảm bảo số dư tài khoản là dữ liệu chỉ đọc (read-only) từ bên ngoài, biến động số dư bắt buộc phải đi qua các cổng kiểm soát nghiệp vụ là deposit() và withdraw().
  + Đối với 'account_name': Cung cấp cả getter và setter để bẫy lỗi dữ liệu thô. Khi có yêu cầu thay đổi, setter chịu trách nhiệm loại bỏ khoảng trắng thừa (.strip()) và ép chữ in hoa (.upper()) trước khi lưu vào thuộc tính ẩn, đồng thời chặn đứng các trường hợp tên rỗng nhằm bảo toàn tính chính xác của cơ sở dữ liệu.

2. Phân định vai trò và kiến trúc các Method cấp Lớp
- Phương thức Tĩnh (@staticmethod) validate_account_number:
  + Bản chất: Hàm này chỉ thực hiện bài toán logic thuần túy là kiểm tra chuỗi ký tự đầu vào (độ dài bằng 10 và chứa toàn số).
  + Kiến trúc: Nó không truy xuất hay thay đổi bất kỳ trạng thái nào của đối tượng (self) hay của lớp (cls). Đặt làm @staticmethod giúp hệ thống "chặn lỗi từ vòng gửi xe", xác thực số tài khoản ngay trên giao diện menu trước khi quyết định cấp phát bộ nhớ để khởi tạo một Object BankAccount mới.
- Phương thức Lớp (@classmethod) update_transaction_fee:
  + Bản chất: Phí giao dịch (transaction_fee) là một chính sách chung áp dụng đồng bộ cho toàn bộ hệ thống ngân hàng tại một thời điểm, không phải tài sản riêng của từng khách hàng.
  + Kiến trúc: Khi sử dụng tham số cấp lớp (cls), mọi thay đổi thực hiện bên trong hàm này sẽ tác động trực tiếp và lập tức lên Class Attribute. Giải pháp này giúp hệ thống cập nhật biểu phí mới đồng loạt cho toàn bộ hàng triệu Instance (tài khoản) đang vận hành mà không cần tốn hiệu năng chạy vòng lặp để cập nhật thủ công từng đối tượng.
"""

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, name: str):
        cleaned_name = name.strip()
        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number: str):
        return account_number.isdigit() and len(account_number) == 10
    
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        total = amount + self.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total
        return True

    def display_info(self):
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")


def add_account():
    print("--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        acc_number = input("Nhập số tài khoản 10 chữ số: ").strip()
        if not BankAccount.validate_account_number(acc_number):
            print("Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.")
            continue
        break

    while True:
        acc_name = input("Nhập tên chủ tài khoản: ").strip()
        if not acc_name:
            print("Tên tài khoản không được để trống")
            continue
        break

    new_account = BankAccount(acc_number, acc_name)
    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {acc_number}")
    print(f"Tên chủ tài khoản: {new_account.account_name}")
    return new_account


def show_acc_info(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    print("--- THÔNG TIN TÀI KHOẢN ---")
    current_account.display_info()


def transfer_money(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    
    print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền\n2. Rút tiền")
    choice = input("Chọn loại giao dịch (1-2): ").strip()

    match choice:
        case "1":
            try:
                amount = int(input("Nhập số tiền giao dịch: "))
                if current_account.deposit(amount):
                    print(f"Nạp tiền thành công: +{amount:,} VND")
            except ValueError:
                print("Vui lòng nhập số tiền hợp lệ dạng số nguyên!")
                return
                
        case "2":
            try:
                amount = int(input("Nhập số tiền giao dịch: "))
                if current_account.withdraw(amount):
                    print(f"Rút tiền thành công: -{amount:,} VND")
                    print(f"Phí giao dịch: {current_account.transaction_fee:,} VND")
            except ValueError:
                print("Vui lòng nhập số tiền hợp lệ dạng số nguyên!")
                return
        case _:
            print("Lựa chọn không hợp lệ.")
            return
        
    print(f"Số dư mới: {current_account.balance:,} VND")


def update_name(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    old_name = current_account.account_name
    current_account.account_name = new_name
    if current_account.account_name != old_name:
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")


def change_system_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        BankAccount.update_transaction_fee(new_fee)
    except ValueError:
        print("Vui lòng nhập mức phí hợp lệ dạng số nguyên!")


def display_menu():
    print("===== VIETCOMBANK DIGIBANK SIMULATOR =====\n"
          "1. Mở tài khoản mới\n"
          "2. Xem thông tin tài khoản\n"
          "3. Giao dịch Nạp / Rút tiền\n"
          "4. Cập nhật Tên chủ tài khoản\n"
          "5. Đổi phí giao dịch hệ thống\n"
          "6. Thoát chương trình\n"
          "==========================================")


def main():
    current_account = None
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                current_account = add_account()
            case "2":
                show_acc_info(current_account)
            case "3":
                transfer_money(current_account)
            case "4":
                update_name(current_account)
            case "5":
                change_system_fee()
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Chọn lại!")


if __name__ == "__main__":
    main()