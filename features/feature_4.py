def upgrade_plan(current_account):
    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
    print(f"Gói cước hiện tại: {current_account.plan}")
    print("Các gói có sẵn:")
    print("  1. Basic")
    print("  2. Standard")
    print("  3. Premium")

    choice = input("Chọn gói (1-3): ").strip()

    match choice:
        case "1":
            current_account.upgrade_plan("Basic")
        case "2":
            current_account.upgrade_plan("Standard")
        case "3":
            current_account.upgrade_plan("Premium")
        case _:
            print("Lựa chọn không hợp lệ!")