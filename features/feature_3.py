from models.netflix_account import NetflixAccount


def add_profile(current_account):
    print("\n--- THÊM NGƯỜI XEM ---")
    print(f"Số Profile hiện tại: {len(current_account.profiles)}/{NetflixAccount.max_profiles}")
    profile_name = input("Nhập tên người xem: ").strip()
    if not profile_name:
        print("Tên người xem không được để trống!")
        return
    current_account.add_profile(profile_name)