from features import register, view_account, add_profile, upgrade_plan, update_policy


def _require_account(current_account):
    """Guard: checks if an account exists before allowing operations."""
    if current_account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        return False
    return True


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                current_account = register()
            case "2":
                if _require_account(current_account):
                    view_account(current_account)
            case "3":
                if _require_account(current_account):
                    add_profile(current_account)
            case "4":
                if _require_account(current_account):
                    upgrade_plan(current_account)
            case "5":
                update_policy()
            case "6":
                print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6!")


if __name__ == "__main__":
    main()