from models.netflix_account import NetflixAccount


def register():
    print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")

    while True:
        email = input("Nhập email: ").strip()
        if NetflixAccount.validate_email(email):
            break
        print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")

    account = NetflixAccount(email)

    while True:
        password = input("Nhập mật khẩu (ít nhất 6 ký tự): ").strip()
        try:
            account.password = password
            break
        except ValueError as e:
            print(f"Lỗi: {e}. Vui lòng nhập lại.")

    print(f"\nĐăng ký thành công! Chào mừng đến với {NetflixAccount.platform_name}!")
    print(f"Email: {account.email}")
    print(f"Gói cước mặc định: {account.plan}")
    return account