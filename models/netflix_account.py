class NetflixAccount:
    """
    Represents a Netflix user account.

    Class Attributes:
        platform_name (str): Name of the streaming platform.
        max_profiles (int): Maximum number of profiles allowed per account.
                            Shared across all instances — changing it affects everyone.
    """

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        """
        Initialize a new account with email.
        __password and __plan use name mangling (__) so they cannot be
        accessed or modified directly from outside the class.
        Default plan is "Basic". Default password is empty until set via setter.
        """
        self.email = email
        self.__password = None   # Set via setter after __init__
        self.__plan = "Basic"
        self.profiles = []

    # --- @property: password is read-only from outside (returns masked string) ---

    @property
    def password(self):
        """Getter: always returns masked string to protect the real password."""
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Setter: validates password length before storing.
        Raises ValueError if password is shorter than 6 characters.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    # --- @property: plan is read-only, no setter to prevent external tampering ---

    @property
    def plan(self):
        """Getter: read-only access to the private __plan attribute."""
        return self.__plan

    # --- Instance Methods ---

    def add_profile(self, profile_name):
        """
        Adds a viewer profile to this account.
        Checks against the class-level max_profiles before adding.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print(f"Đã thêm người xem '{profile_name}' thành công!")

    def upgrade_plan(self, new_plan):
        """
        The only valid way to change __plan.
        Only accepts: Basic, Standard, Premium.
        """
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan not in valid_plans:
            print(f"Gói cước không hợp lệ! Vui lòng chọn: {', '.join(valid_plans)}")
            return
        self.__plan = new_plan
        print(f"Nâng cấp gói cước thành công! Gói hiện tại: {self.__plan}")

    def display_info(self):
        """Displays account info. Password is shown masked via @property."""
        profile_list = ", ".join(self.profiles) if self.profiles else "Chưa có người xem"
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")   # Calls @property → returns "********"
        print(f"Gói cước: {self.__plan}")
        print(f"Số Profile: {len(self.profiles)}/{NetflixAccount.max_profiles}")
        print(f"Danh sách người xem: {profile_list}")

    # --- @classmethod: updates the shared class attribute for ALL instances ---

    @classmethod
    def update_max_profiles(cls, new_limit):
        """
        Class method: changes max_profiles at the class level.
        Because all instances share this attribute, the new limit
        takes effect immediately for every existing account.
        """
        cls.max_profiles = new_limit

    # --- @staticmethod: pure utility, no self/cls needed ---

    @staticmethod
    def validate_email(email):
        """
        Static method: validates email format.
        Does not need instance or class context — works as a standalone utility.
        Returns True if email contains both '@' and '.', otherwise False.
        """
        return "@" in email and "." in email