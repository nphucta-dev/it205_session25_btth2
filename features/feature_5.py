from models.netflix_account import NetflixAccount


def update_policy():
    print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN) ---")
    print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")

    try:
        new_limit = int(input("Nhập số lượng Profile tối đa mới: ").strip())
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
        return

    if new_limit <= 0:
        print("Giới hạn Profile phải lớn hơn 0!")
        return

    NetflixAccount.update_max_profiles(new_limit)
    print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")