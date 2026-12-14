# Player Class (Python)

Простая реализация класса `Player` на языке Python для управления базовыми характеристиками и действиями игрока (использование зелий щита и строительство стен).

## 📋 Описание функционала

Класс `Player` включает в себя:
* **Атрибуты при создании (`__init__`):**
  * `name` — имя игрока.
  * `shield` — уровень щита (по умолчанию `0`, максимум `100`).
  * `materials` — количество строительных материалов (по умолчанию `50`).
* **Методы:**
  * `drink_potion()` — восстанавливает `25` единиц щита (не превышая лимит в `100`).
  * `build_wall()` — тратит `10` единиц материалов на постройку стены или выводит сообщение об их нехватке.

## 🚀 Установка и запуск

1. Убедитесь, что у вас установлен **Python 3**.
2. Сохраните код в файл, например `main.py`.
3. Запустите скрипт через терминал:

```bash
python main.py
```

## 💻 Пример использования

```python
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

player1 = Player("Алекс")
player2 = Player("Макс")

player1.drink_potion()
player2.build_wall()

print(f"{player1.name}: щит = {player1.shield}, материалы = {player1.materials}")
print(f"{player2.name}: щит = {player2.shield}, материалы = {player2.materials}")
```

### Результат вывода в консоль:
```text
Алекс: щит = 25, материалы = 50
Макс: щит = 0, материалы = 40
```
