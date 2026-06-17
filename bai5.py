from abc import ABC, abstractmethod


class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        if isinstance(self, Pet) and not isinstance(self, Dragon):
            return Pet(
                f"{self.name} {other.name}",
                bonus_atk=self.bonus_atk + other.bonus_atk,
                level=self.level + 1
            )

        if isinstance(self, Mount) and not isinstance(self, Dragon):
            return Mount(
                f"{self.name} {other.name}",
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=self.level + 1
            )

        if isinstance(self, Dragon):
            return Dragon(
                f"{self.name} {other.name}",
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=self.level + 1
            )

        raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

    @abstractmethod
    def unleash_skill(self):
        pass


class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")


class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, level=1):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed
        )

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


if __name__ == "__main__":
    print("===== TEST BẪY 1 =====")

    try:
        test = Companion("Test")
    except TypeError as e:
        print("Lỗi:", e)

    print("\n===== TEST LAI TẠO PET =====")

    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    p3 = p1 + p2

    print(f"Tên: {p3.name}")
    print(f"Level: {p3.level}")
    print(f"Atk: {p3.bonus_atk}")

    print("\n===== TEST BẪY 2 =====")

    m1 = Mount("Ngựa", bonus_speed=10)

    try:
        result = p1 + m1
    except TypeError as e:
        print("Lỗi:", e)

    try:
        result = p1 + 10
    except TypeError as e:
        print("Lỗi:", e)

    print("\n===== TEST DRAGON =====")

    d1 = Dragon(
        "Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print(f"Tên: {d1.name}")
    print(f"Atk: {d1.bonus_atk}")
    print(f"Speed: {d1.bonus_speed}")

    print("\n===== TEST POLYMORPHISM =====")

    equipped = [p3, m1, d1]

    for companion in equipped:
        companion.unleash_skill()
