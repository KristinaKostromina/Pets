class Pet():
    def __init__(self, name, pet_type):
        self.name = name
        self.pet_type = pet_type
        self.hunger = 5
        self.happiness = 5
        self.energy = 5
        self.clear = 5
        self.age = 0

    def show_status(self):
        print(f"\nПитомец: {self.name}")
        print(f"Голод: {self.hunger}")
        print(f"Счастье: {self.happiness}")
        print(f"Энергия: {self.energy}")
        print(f"Чистота: {self.clear}")


    def feed(self):
        if self.hunger > 0:
            self.hunger -= 3
            if self.hunger < 0:
                self.hunger = 0
                self.happiness -= 1
                self.clear -= 1
                self.energy -= 2
            print(f"{self.name} покушал.")
        else:
            print(f"{self.name} не голоден.")

    def washing(self):
        if self.clear > 0:
            self.clear += 3
            if self.clear < 0:
                self.clear = 0
                self.energy -= 1
                self.happiness -= 1
                self.feed += 1
            print(f"{self.name} помылся.")
        else:
            print(f"{self.name} не грязный.")

    def walk(self):
        if self.energy >= 2:
            self.happiness += 3
            self.hunger += 1
            self.energy -= 2
            self.age += 1
            self.clear -= 2
            print(f"{self.name} погулял.")
        else:
            print(f"{self.name} устал.")
       
    def rest(self):
        self.energy += 2
        if self.energy > 10:
            self.energy = 10
            self.age += 1
            self.clear -= 2
            self.happiness -= 2
            self.hunger += 2
        print(f"{self.name} отдохнул.")
        


pets = []        # список питомцев
current_pet = None  # выбранный питомец


while True:
    print("\n=== МЕНЮ ===")
    print("1 - Добавить питомца")
    print("2 - Показать всех питомцев")
    print("3 - Выбрать питомца")
    print("4 - Действия с питомцем")
    print("5 - Выход")

    choice = input("Выбор: ")

    # 1. Добавление
    if choice == "1":
        name = input("Введите имя питомца: ")
        pet_type = input("Ведите тип питомца: ")
    
        pet = Pet(name, pet_type)

        pets.append(pet)
        
        print(f"Питомец {name} добавлен!")

    # 2. Просмотр списка
    elif choice == "2":
        if len(pets) == 0:
            print("Питомцев нет.")
        else:
            print("\nСписок питомцев:")
            for i in range(len(pets)):
                print(f"{i + 1}. Имя- {pets[i].name} Возраст- {pets[i].age} Тип-{pets[i].pet_type}")

    # 3. Выбор питомца
    elif choice == "3":
        if len(pets) == 0:
            print("Сначала добавьте питомца.")
        else:
            for i in range(len(pets)):
                print(f"{i + 1}. {pets[i].name}")

            index = int(input("Выберите номер: ")) - 1

            if 0 <= index < len(pets):
                current_pet = pets[index]
                print(f"Вы выбрали: {current_pet.name}")
            else:
                print("Неверный выбор.")

    # 4. Действия
    elif choice == "4":
        if current_pet is None:
            print("Сначала выберите питомца.")
        else:
            while True:
                current_pet.show_status()

                print("\n1 - Покормить")
                print("2 - Погулять")
                print("3 - Отдых")
                print("4 - Назад")

                action = input("Действие: ")

                if action == "1":
                    current_pet.feed()
                elif action == "2":
                    current_pet.walk()
                elif action == "3":
                    current_pet.rest()
                elif action == "4":
                    break
                else:
                    print("Ошибка.")

    elif choice == "5":
        print("Выход из программы.")
        break

    else:
        print("Неверный ввод.")