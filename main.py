class Player:
    def __init__(self, name):
        self.name = name
        self.shield = 0
        self.materials = 50

    def drink_potion(self):
        self.shield = min(100, self.shield + 25)

    def build_wall(self):
        if self.materials >= 10:
            self.materials -= 10
        else:
            print("Не хватает материалов")

# Создаем два объекта (двух игроков)
player1 = Player("Алекс")
player2 = Player("Макс")

# Пример проверки их характеристик и методов
player1.drink_potion()
player2.build_wall()

print(f"{player1.name}: щит = {player1.shield}, материалы = {player1.materials}")
print(f"{player2.name}: щит = {player2.shield}, материалы = {player2.materials}")
