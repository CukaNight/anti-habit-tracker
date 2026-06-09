import time
import json
import os

HABITS_FILE = "habits.json"

def load_habits():
    if os.path.exists(HABITS_FILE):
        with open("habits.json", "r", encoding='utf-8') as file:
            data = json.load(file)
            return(data)
    else:
        return[]

def save_habits(habits):
    with open("habits.json", "w", encoding='utf-8') as file:
        json.dump(habits, file, indent=4, ensure_ascii=False)
    

print("Привет, это твой трекер анти-привычки,\nс помощью него ты сможешь отслеживать,\nкакую плохиую привычку и сколько ты их уже не делаешь.")

while True:
    habits = load_habits()

    print("\n1. Добавить привычку")
    print("2. Изменить количество дней")
    print("3. Показать привычки")
    print("4. Удалить привычку")
    print("5. Выход")

    try:
        choise = int(input("Твой выбор: "))
    except ValueError:
            print("Ошибка! Введи число.")
            continue

    if choise == 1:
        names = input("Твоя привычка: ")
        try:
            day = int(input("Сколько дней ты уже её не делаешь: "))
        except ValueError:
            print("Ошибка! Введи число.")
            continue

        if habits:
            next_id = max(habit["id"] for habit in habits) +1
        else:
            next_id = 1

        new_habits = {"id": next_id, "name": names, "days": day}

        habits.append(new_habits)
        save_habits(habits)




    elif choise == 2:
        if not habits:
            print("У тебя нету привычек. Создай первую через пункт 1!")
            continue
        else:
            for i, habit in enumerate(habits, start=1):
                print(f"{i}. {habit['name']}: {habit['days']} дней без срыва.")

        try:
            vibor = int(input("Какой номер у привычки: "))
        except ValueError:
            print("Ошибка! Введи число.")
            continue

        if vibor < 1 or vibor > len(habits):
            print(f"Всего привычек {len(habits)}. Введи номер от 1 до {len(habits)}")
            continue

        index = vibor-1

        selected_habit = habits[index]

        try:
            the_day = int(input("Сколько дней ты уже её не делаешь: "))
        except ValueError:
            print("Ошибка! Введи число.")
            continue

        selected_habit["days"] = the_day
        habits[index] = selected_habit
        save_habits(habits)
        print("Количество дней изменено")


    elif choise == 3:
        if not habits:
            print("У тебя нету привычек. Создай первую через пункт 1!")
            continue
        else:
            for i, habit in enumerate(habits, start=1):
                print(f"{i}. {habit['name']}: {habit['days']} дней без срыва.")

    elif choise == 4:
        if not habits:
            print("У тебя нету привычек. Создай первую через пункт 1!")
            continue
        else:
            for i, habit in enumerate(habits, start=1):
                print(f"{i}. {habit['name']}: {habit['days']} дней без срыва.")
        print("\n🗑️  Удаление привычки")

        try:
            vibor = int(input("Какую привычку удалить? (номер): "))
        except ValueError:
            print("Ошибка! Введи число.")
            continue
        

        if vibor < 1 or vibor > len(habits):
            print(f"Всего привычек {len(habits)}. Введи номер от 1 до {len(habits)}")
            continue

        index = vibor-1

        habits.pop(index)
        save_habits(habits)
        print("✅ Привычка удалена!")


    elif choise == 5:
        print("Завершение програмы через...")
        time.sleep(5)
        break
    else:
        print("Выберите пункт от 1 до 5!")
