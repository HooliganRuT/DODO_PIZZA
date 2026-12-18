import json

shop_name = "Пиццерия Додо"
print(f"!!Добро пожаловать в «{shop_name}»!!")

# menu = {
#   "Пепперони": 329,
#   "Маргарита": 359,
#   "Четыре сыра": 1500,
#   "Четыре сезона": 499,
#   "Ветчина и грибы": 339,
#   "Сырный цыплёнок": 439,
#   "Жульон": 389,
#   "Карбонара": 439,
#   "Гавайская": 339,
#   "Вегетарианская": 699,
#   "Мексиканская": 859,
#   "Мясная": 919,
#   "Деревенская": 259,
#   "Диабло": 289,
#   "Том Ям": 619,
#   "Дзинки-пицца": 829,
#   "Нежный лосось": 539,
#   "Чикаго-микс": 899,
#   "Брауни": 549,
#   "Домашняя": 479,
#   "Нежняя": 470,
#   "Мясное барбекю": 859,
#   "Альфредо": 899,
#   "Маленькая Италия": 910,
#   "Большая Бонанза": 919,
#   "Чикен-Бамбони": 365,
#   "Бекон и Салями": 259
# }


file = open("menu.json", "r", encoding="utf-8")
menu = json.load(file)
file.close()

users = {
    "Админ": "12345",
    "Guest": "Guest",
}

basket = []
all_sum = 0
all_sum_admin = 0

console_true = False
account_true = False



def open_menu():
    print("Меню:")
    for name, price in menu.items():
        print(f"- {name} - {price} руб.")


def add_prod():
    global all_sum
    name_prod = input("Введите название товара для добавления: ")
    if name_prod not in menu:
        print("\033[91mТакого товара нет в меню.\033[0m")
    else:
        basket.append(name_prod)
        all_sum += menu[name_prod]
        print("Товар добавлен")


def delete_prod():
    global all_sum
    name_prod = input("Введите название товара для удаления: ")
    if name_prod not in basket:
        print("\033[91mЭтого товара нет в корзине.\033[0m")
    else:
        basket.remove(name_prod)
        all_sum -= menu[name_prod]
        print("Товар удалён")


def clear_basket():
    global all_sum
    oper_clear = input("Вы уверены? (Да/Нет): ")
    if oper_clear == "Да":
        basket.clear()
        all_sum = 0
        print("Корзина очищена.")


def print_basket():
    print("В корзине:")
    if not basket:
        print("Пусто.")
    for i in basket:
        print(f"- {i} - {menu[i]} руб.")
    print(f"Итоговая сумма: {all_sum}")


def make_order():
    global all_sum, all_sum_admin
    name = input("Введите Фамилию, Имя и Отчество: ")
    age = input("Введите Ваш возраст: ")
    phone = input("Введите Ваш номер телефона: ")
    town = input("Введите название города, в котором Вы живёте: ")
    street = input("Введите название улицы, где Вы живёте: ")
    house = input("Введите номер дома, где Вы живёте: ")
    flat = input("Введите номер квартиры, где Вы живёте: ")

    print()
    print(f"Заказ оформлен! Менеджер свяжется с Вами по телефону: {phone}")
    print(f"Адрес доставки: {town}, {street} {house}, кв. {flat}\n")
    print("Состав заказа:")
    for i in basket:
        print(f"- {i} - {menu[i]} руб.")
    print(f"Итоговая сумма: {all_sum}")

    all_sum_admin += all_sum

    users_file = open("users_file.txt", "a")
    users_file.write(f"ФИО: {name}\n")
    users_file.write(f"Возраст: {age}\n")
    users_file.write(f"Номер телефона: {phone}\n")
    users_file.write(f"Адрес: г. {town}, {street} {house}, кв. {flat}\n")

    users_file.write("\nЗаказ:\n")
    for i in basket:
        users_file.write(f"- {i} - {menu[i]} руб.\n")
    users_file.write(f"Итоговая сумма: {all_sum} руб.\n\n")

    all_sum = 0
    basket.clear()




def console():
    global console_true, shop_name, users
    print("\033[91m" + "=" * 50)
    print("Доступные действия для администратора:")
    print("1) Посмотреть меню (М)")
    print("2) Добавить товар в меню")
    print("3) Удалить товар из меню")
    print("4) Очистить меню (К)")
    print("5) Изменить цену товара")
    print("6) Узнать итоговую выручку")
    print("7) Вывести историю заказов")
    print("8) Изменить название магазина")
    print("9) Изменить пароль администратора")
    print("10) Выйти из режима разработчика (Е)")
    print("=" * 50 + "")

    oper_console = input("Введите номер действия: \033[0m").strip()

    if oper_console in ("1", "М"):
        open_menu()
    elif oper_console == "2":
        add_prod_in_menu()
    elif oper_console == "3":
        del_prod_in_menu()
    elif oper_console in ("4", "К"):
        clear_menu()
    elif oper_console == "5":
        change_price_in_menu()
    elif oper_console == "6":
        print(f"Итоговая выручка: {all_sum_admin} руб.")
    elif oper_console == "7":
        try:
            users_file = open("users_file.txt", "r")
            content = users_file.read()
            users_file.close()

            if content:
                print("=== ИСТОРИЯ ЗАКАЗОВ ===")
                print(content)
            else:
                print("Файл пока пуст.")
        except FileNotFoundError:
            print("Заказов ещё не было (файл не найден).")
    elif oper_console == "8":
        new_name = input("Введите новое название магазина: ")
        if new_name:
            shop_name = new_name
            print("Название изменено.")
    elif oper_console == "9":
        users["Админ"] = input("Введите новый пароль: ")
        print("Пароль изменён.")
    elif oper_console in ("10", "Е"):
        oper_exit = input("Вы уверены, что хотите выйти? (Да/Нет): ")
        if oper_exit == "Да":
            print("\033[91mВыход из режима разработчика\033[0m")
            console_true = False
    else:
        error()


def add_prod_in_menu():
    name = input("Введите название товара: ")
    if not name:
        print("\033[91mНазвание не может быть пустым.\033[0m")
        return
    price = input("Введите цену товара: ")
    menu[name] = price
    print("Товар добавлен.")


def del_prod_in_menu():
    name = input("Введите название товара для удаления: ")
    if name not in menu:
        print("Этого товара нет в меню.")
    else:
        del menu[name]
        print("Товар удалён.")


def clear_menu():
    oper_cl = input("Вы уверены? (Да/Нет): ")
    if oper_cl == "Да":
        menu.clear()
        print("Меню очищено.")


def change_price_in_menu():
    name = input("Введите название товара, у которого хотите поменять цену: ")
    if name not in menu:
        print("Этого товара нет в меню.")
    else:
        new_price = input("Введите новую цену товара: ")
        menu[name] = new_price
        print("Цена товара изменена.")


def error():
    print("\033[91m!!Введите правильный номер!!\033[0m")


def sign_up():
    global account_true
    print("Пройдите регистрацию!")
    login = input("Введите Свой новый логин: ")
    if login in users:
        print("\033[91mТакой логин уже занят.\033[0m")
        return
    if login == "Админ":
        print("\033[91mПрава на этот логин имеют только админы!!.\033[0m")
        return
    password = input("Введите Свой новый пароль: ")
    users[login] = password
    account_true = True
    print("Аккаунт создан, вы вошли!")


def sign_in():
    global account_true, console_true
    login_input = input("Введите Свой логин: ")
    password_input = input("Введите Свой пароль: ")

    if (login_input in users) and (users[login_input] == password_input):
        if login_input == "Админ":
            console_true = True
        print("Вы успешно вошли!")
        account_true = True
    else:
        print("Неправильный логин или пароль!")


while True:
    if not account_true:
        oper_reg = input("Вы зарегистрированы здесь? (Да/Нет): ").strip()
        if oper_reg == "Да":
            sign_in()
        else:
            sign_up()
    else:
        if not console_true:
            print("=" * 50)
            print(f"Доступные действия:")
            print("1) Посмотреть меню (М)")
            print("2) Добавить товар в корзину")
            print("3) Удалить товар из корзины")
            print("4) Очистить корзину (К)")
            print("5) Посмотреть корзину (Б)")
            print("6) Сделать заказ (З)")
            print("7) Выйти из аккаунта")
            print("8) Выйти из пиццерии")
            print("=" * 50)

            oper = input("Введите номер действия: ")

            if oper in ("1", "М"):
                open_menu()
            elif oper == "2":
                add_prod()
            elif oper == "3":
                delete_prod()
            elif oper in ("4", "К"):
                clear_basket()
            elif oper in ("5", "Б"):
                print_basket()
            elif oper in ("6", "З"):
                if basket:
                    make_order()
                else:
                    print("Корзина пуста.")
            elif oper == "7":
                oper_leave = input("Вы уверены, что хотите выйти из аккаунта? (Да/Нет): ")
                if oper_leave == "Да":
                    print("Выход из аккаунта!")
                    account_true = False
                    console_true = False
            elif oper == "8":
                oper_exit = input("Вы уверены, что хотите выйти? (Да/Нет): ")
                if oper_exit == "Да":
                    print(f"До свидания! Ждём вас снова в {shop_name}!")
                    break
            else:
                error()
        else:
            console()
