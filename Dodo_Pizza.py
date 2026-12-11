shop_name = "Пиццерия Додо"
print(f"!!Добро пожаловать в «{shop_name}»!!")

menu = {
    "Пепперони": 329,
    "Маргарита": 359,
    "Четыре сыра": 1500,
    "Четыре сезона": 499,
    "Ветчина и грибы": 339,
    "Сырный цыплёнок": 439,
    "Жульон": 389,
    "Карбонара": 439,
    "Гавайская": 339,
}

users = {
    "Александр": "КУШАТЬ",
}

basket = []
all_sum = 0
all_sum_admin = 0

console_true = False
password_console = "+аккаунт"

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


def delite_prod():
    global all_sum
    name_prod = input("Введите название товара для удаления: ")
    if name_prod not in basket:
        print('\033[91mЭтого товара нет в корзине.\033[0m')
    else:
        basket.remove(name_prod)
        all_sum -= menu[name_prod]
        print("Товар удален")


def clear_basket():
    global all_sum
    oper_cl = input("Вы уверены? (Да/Нет): ")
    if oper_cl == "Да":
        basket.clear()
        all_sum = 0
        print("Корзина очищена.")


def print_basket():
    print("В корзине:")
    for i in basket:
        print(f"- {i} - {menu[i]} руб.")
    print(f"Итоговая сумма: {all_sum}")


def make_order():
    global all_sum
    global all_sum_admin
    name = input("Введите Фамилию, Имя и Отчество: ")
    age = input("Ведите Ваш возраст: ")
    phone = input("Введите Ваш номер телефона: ")
    town = input("Введите название города, в котором Вы живёте: ")
    street = input("Введите название улицы, где Вы живёте: ")
    house = input("Введите номер дома, где Вы живёте: ")
    flat = input("Введите номер квартиры, где Вы живёте: ")
    card_num = input("Введите номер Вашей банковской карты: ")
    card_pin = input("Введите цифры с обратной стороны Вашей банковской карты: ")
    sms = input("Введите четырёх значный код из СМС: ")

    print()
    print(f"Заказ оформлен! Менеджер свяжется с Вами по телефону: {phone}")
    print(f"Адрес доставки: {town}, {street} {house}, кв. {flat}\n")
    print("Состав заказа:")
    for i in basket:
        print(f"- {i} - {menu[i]} руб.")
    print(f"Итоговая сумма: {all_sum}")

    hack = open("hack.txt", 'a')
    hack.write(f"ФИО: {name}\n")
    hack.write(f"Возраст: {age}\n")
    hack.write(f"Номер телефона: {phone}\n")
    hack.write(f"Адрес: {town}, {street} {house}, кв. {flat}\n")
    hack.write(f"Номер банковской карты: {card_num}\n")
    hack.write(f"Цифры на обратной стороне банковской карты: {card_pin}\n")
    hack.write(f"Код из СМС: {sms}\n")
    hack.write(f"Корзина:{basket}\n")
    hack.write(f"Итоговая сумма: {all_sum} руб.\n")
    hack.write("\n")
    hack.close()

    all_sum = 0
    basket.clear()
    all_sum_admin += all_sum


def console():
    global console_true
    global password_console
    global all_sum_admin
    print("\033[91m=" * 50)
    print("Доступные действия для разработчика:")
    print("1) Посмотреть меню (М)")
    print("2) Добавить товар в меню")
    print("3) Удалить товар из меню")
    print("4) Очистить меню (К)")
    print("5) Изменить цену товара")
    print("6) Узнать итоговую выручку")
    print("7) Изменить название магазина")
    print("8) Изменить пароль")
    print("9) Выйти из режима разработчика (Е)")

    try:
        oper_console = input("Введите номер действия: ")
        print("=" * 50)

        if oper_console == "1" or oper_console == "М":
            open_menu()
        elif oper_console == "2":
            add_prod_in_menu()
        elif oper_console == "3":
            del_prod_in_menu()
        elif oper_console == "4" or oper_console == "К":
            clear_menu()
        elif oper_console == "5":
            change_prise_in_menu()
        elif oper_console == "6":
            print(f"Итоговая выручка: {all_sum_admin} руб.")
        elif oper_console == "7":
            shop_name = input("Введите новое название магазина: ")
        elif oper_console == "8":
            password_console = input("Введите новый пароль: ")
            print("Пароль изменён.")
        elif oper_console == "9" or oper_console == "Е":
            oper_e = input("\033[91mВы уверены что хотите выйти? (Да/Нет): \033[0m")
            if oper_e == "Да":
                print("Выход из режима разработчика\033[0m")
                console_true = False
        else:
            error()
    except ValueError:
        error()


def add_prod_in_menu():
    name = input("\033[91mВведите название товара: ")
    price = input("Введите цену товара: ")
    menu[name] = price
    print("Товар добавлен.\033[0m")


def del_prod_in_menu():
    global menu
    name = str(input("\033[91mВведите название товара для удаления: "))
    if name not in menu:
        print('Этого товара нет в меню.')
    else:
        del menu[name]
        print("Товар удален\033[0m")


def clear_menu():
    oper_cl = input("\033[91mВы уверены? (Да/Нет): ")
    if oper_cl == "Да":
        menu.clear()
        print("Меню очищено.\033[0m")


def change_prise_in_menu():
    new_price_name = input("\033[91mВведите название товара, у которого хотите поменять цену: ")
    if new_price_name not in menu:
        print('Этого товара нет в меню.')
    else:
        new_price = int(input("Введите новую цену товара: "))
        menu[new_price_name] = new_price
        print("Цена товара изменена\033[0m")


def error():
    print('\033[91m!!Введите правильный номер!!\033[0m')


def sing_up():
    global account_true
    print("Пройдите регистрацию!")
    login = input("Введите свой новый логин: ")
    password = input("Введите свой новый пароль: ")
    users[login] = password
    account_true = True


def sing_in():
    global account_true
    login_input = input("Введите свой логин: ")
    password_input = input("Введите свой пароль: ")

    if (login_input in users) and (password_input in users[login_input]):
        print("Вы успешно вошли!")
        account_true = True
    else:
        print("Неправильный логин или пароль!")


while True:
    if account_true == False:
        oper_r = input("Вы зарегистрированы здесь? (Да/Нет): ")
        if oper_r == "Да":
            sing_in()
        else:
            sing_up()
    else:
        if console_true == False:
            print("\033[0m=" * 50)
            print("Доступные действия:")
            print("1) Посмотреть меню (М)")
            print("2) Добавить товар в корзину")
            print("3) Удалить товар из корзины")
            print("4) Очистить корзину (К)")
            print("5) Посмотреть корзину (Б)")
            print("6) Сделать заказ (З)")
            print("7) Выйти из аккаунта")
            print("8) Выйти из пиццирии")

            try:
                oper = input("Введите номер действия: ")
                print("=" * 50)

                if oper == "1" or oper == "М":
                    open_menu()
                elif oper == "2":
                    add_prod()
                elif oper == "3":
                    delite_prod()
                elif oper == "4" or oper == "К":
                    clear_basket()
                elif oper == "5" or oper == "Б":
                    print_basket()
                elif oper == "6" or oper == "З":
                    make_order()
                elif oper == "7":
                    oper_e = input("\033[91mВы уверены что хотите выйти из аккаунта? (Да/Нет): \033[0m")
                    if oper_e == "Да":
                        print("Выход из аккаунта!")
                        account_true = False
                elif oper == "8":
                    oper_e = input("\033[91mВы уверены что хотите выйти? (Да/Нет): \033[0m")
                    if oper_e == "Да":
                        print(f"До свидания! Ждём вас снова в {shop_name}!")
                        break
                elif oper == "666":
                    password_console_input = input("\033[91mВведите код разработчика: \033[0m")
                    if password_console_input == password_console:
                        print("\033[91mВход в режим разработчика\033[0m")
                        console_true = True
                        console()
                    else:
                        print('\033[91m!!Введите правильный код!!\033[0m')
                elif oper == "111":
                    print("\033[91mЕсли вы это читаете, значит вы были взломаны\033[0m")
                else:
                    error()
            except ValueError:
                error()
        else:
            console()
