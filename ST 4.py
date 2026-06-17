# 1. Abstract Base Class (ABC)
# Lớp Equipment là lớp trừu tượng dùng làm khuôn mẫu cho các loại vũ khí.
# Hàm:
# @abstractmethod
# def calculate_total_damage()
# bắt buc các lớp con như Weapon, MagicSword phải tự định nghĩa cách tính sát thương riêng.

# Nhờ đó không thể khởi tạo trực tiếp: Equipment()
# và tránh trường hợp lập trình viên quên viết hàm tính sát thương khi tạo lớp mới như Bow.

# 2. Multiple Inheritance và MRO
# Lớp: class MagicSword(Weapon, MagicMixin)
# kế thừa từ cả Weapon và MagicMixin.

# Thứ tự MRO:MagicSword → Weapon → MagicMixin → Equipment → ABC → object

# Trong hàm __init__(), cần khởi tạo cả Weapon và MagicMixin để đối tượng có đầy đủ thuộc tính:
# name
# base_damage
# upgrade_level
# magic_power

# 3. Polymorphism
# Trong chức năng xem kho:

# for item in inventory:
#     item.calculate_total_damage()

# Chương trình không cần biết item là Weapon hay MagicSword.

# Mỗi đối tượng sẽ tự gọi đúng hàm tính sát thương của mình. Đây chính là tính đa hình (Polymorphism).

# 4. Operator Overloading
# Hàm __gt__()
# Dùng toán tử:weapon1 > weapon2

# để so sánh sát thương tổng của hai vũ khí.

# Hàm __add__()
# Dùng toán tử:new_weapon = weapon1 + weapon2

# để dung hợp hai vũ khí.

# Base Damage mới = tổng Base Damage của 2 vũ khí.
# Upgrade Level mới = tổng cấp cường hóa.
# Kết quả trả về một đối tượng Weapon mới.



from abc import ABC, abstractmethod


class Equipment(ABC):
    """Lớp trừu tượng cho mọi trang bị"""

    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):
    """Vũ khí vật lý"""

    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return False

        return (self.calculate_total_damage() > other.calculate_total_damage())

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp giữa các trang bị!")
            return None

        new_name = f"Fusion({self.name} + {other.name})"

        new_base_damage = (
            self.base_damage +
            other.base_damage
        )

        new_upgrade_level = (
            self.upgrade_level +
            other.upgrade_level
        )

        return Weapon(
            new_name,
            new_base_damage,
            new_upgrade_level
        )


class MagicMixin:
    """Thuộc tính phép thuật"""

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{self.name} đang phát sáng ma thuật!")


class MagicSword(Weapon, MagicMixin):
    """Kiếm ma thuật"""

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):
        super().__init__(
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):
        return (
            self.base_damage
            + self.upgrade_level * 10
            + self.magic_power
        )


inventory = []


def input_positive_int(message):
    """Nhập số nguyên dương"""

    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số nguyên!")


def show_inventory():
    """Hiển thị kho vũ khí"""

    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")

    if len(inventory) == 0:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc 3.")
        return

    print("-" * 85)
    print(
        f"{'STT':<5}"
        f"{'Tên vũ khí':<30}"
        f"{'Loại':<15}"
        f"{'Cấp':<10}"
        f"{'Sát thương':<10}"
    )
    print("-" * 85)

    for index, item in enumerate(inventory, start=1):

        if isinstance(item, MagicSword):
            weapon_type = "MagicSword"
        else:
            weapon_type = "Weapon"

        print(
            f"{index:<5}"
            f"{item.name:<30}"
            f"{weapon_type:<15}"
            f"{item.upgrade_level:<10}"
            f"{item.calculate_total_damage():<10}"
        )


def forge_weapon():
    """Tạo Weapon"""

    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")

    name = input("Nhập tên vũ khí: ")

    base_damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    upgrade_level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    weapon = Weapon(
        name,
        base_damage,
        upgrade_level
    )

    inventory.append(weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {weapon.upgrade_level}")
    print(
        f"Sát thương tổng: "
        f"{weapon.calculate_total_damage()}"
    )


def forge_magic_sword():
    """Tạo MagicSword"""

    print("\n--- RÈN KIẾM MA THUẬT ---")

    name = input(
        "Nhập tên kiếm ma thuật: "
    )

    base_damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    upgrade_level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    magic_power = input_positive_int(
        "Nhập sức mạnh phép thuật: "
    )

    sword = MagicSword(
        name,
        base_damage,
        upgrade_level,
        magic_power
    )

    inventory.append(sword)

    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {sword.name}")
    print("Loại: MagicSword")
    print(f"Cấp cường hóa: {sword.upgrade_level}")
    print(f"Sát thương gốc: {sword.base_damage}")
    print(f"Sức mạnh phép thuật: {sword.magic_power}")
    print(
        f"Sát thương tổng: "
        f"{sword.calculate_total_damage()}"
    )


def compare_weapon():
    """So sánh 2 vũ khí đầu tiên"""

    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí trong kho để thẩm định!"
        )
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print("\nVũ khí thứ nhất:")
    print(
        f"{weapon1.name}"
        f" | Loại: {type(weapon1).__name__}"
        f" | Sát thương: "
        f"{weapon1.calculate_total_damage()}"
    )

    print("\nVũ khí thứ hai:")
    print(
        f"{weapon2.name}"
        f" | Loại: {type(weapon2).__name__}"
        f" | Sát thương: "
        f"{weapon2.calculate_total_damage()}"
    )

    if weapon1 > weapon2:
        print(
            f"\nKết quả: "
            f"{weapon1.name} mạnh hơn {weapon2.name}."
        )

    elif weapon2 > weapon1:
        print(
            f"\nKết quả: "
            f"{weapon2.name} mạnh hơn {weapon1.name}."
        )

    else:
        print(
            "\nKết quả: Hai vũ khí có sức mạnh ngang nhau."
        )


def fusion_weapon():
    """Dung hợp 2 vũ khí đầu tiên"""

    print("\n--- DUNG HỢP VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí trong kho để dung hợp!"
        )
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...")

    print(
        f"\nVũ khí 1: {weapon1.name}"
        f" | Cấp: {weapon1.upgrade_level}"
        f" | Damage: {weapon1.base_damage}"
    )

    print(
        f"Vũ khí 2: {weapon2.name}"
        f" | Cấp: {weapon2.upgrade_level}"
        f" | Damage: {weapon2.base_damage}"
    )

    new_weapon = weapon1 + weapon2

    if new_weapon is None:
        return

    removed_1 = inventory.pop(0)
    removed_2 = inventory.pop(0)

    inventory.append(new_weapon)

    print("\n>> Dung hợp vũ khí thành công!")

    print(f"Đã xóa khỏi kho: {removed_1.name}")
    print(f"Đã xóa khỏi kho: {removed_2.name}")

    print(f"\nVũ khí mới: {new_weapon.name}")
    print("Loại: Weapon")
    print(
        f"Cấp cường hóa: "
        f"{new_weapon.upgrade_level}"
    )

    print(
        f"Sát thương tổng: "
        f"{new_weapon.calculate_total_damage()}"
    )


def main():

    while True:

        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS =====")
        print("1. Xem kho vũ khí")
        print("2. Rèn Vũ khí Vật lý")
        print("3. Rèn Kiếm Ma Thuật")
        print("4. Thẩm định vũ khí")
        print("5. Dung hợp vũ khí")
        print("6. Thoát game")
        print("=" * 45)

        choice = input(
            "Chọn chức năng (1-6): "
        )

        match choice:

            case "1":
                show_inventory()

            case "2":
                forge_weapon()

            case "3":
                forge_magic_sword()

            case "4":
                compare_weapon()

            case "5":
                fusion_weapon()

            case "6":
                print(
                    "Thoát Lò Rèn. Hẹn gặp lại Anh hùng!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()