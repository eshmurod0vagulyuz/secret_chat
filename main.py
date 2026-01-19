from typing import Callable

from auth import registration
from chat import function
from core.db_settings import execute_query
from core.models import private_chat
from utils import menus


def show_auth_menu() -> Callable | None:
    """
    Show auth menu
    :return: function based on option
    """
    print(menus.auth_menu)
    option = input("Enter your option: ")
    if option == "1":
        if registration.login():
            print(f"Welcome to main menu, {registration.active_user['username']}")
            return show_main_menu()
        print("Username or password is incorrect")

    elif option == "2":
        if registration.register():
            print("Please login now")

    elif option == "3":
        print("Good bye")
        return None

    return show_auth_menu()


def show_main_menu() -> Callable:
    """
    Show main menu to users
    :return: function based on option
    """
    print(menus.main_menu)
    option = input("Enter your option: ")
    if option == "1":
        function.create_new_group()
    elif option == "2":
        function.show_my_groups()
    elif option == "3":
        if function.join_group() == "back_to_menu":
            return show_main_menu()

    elif option == "4":
        print("Goodbye")
        return show_auth_menu()
    else:
        print("Invalid option!")

    return show_main_menu()


if __name__ == '__main__':
    execute_query(private_chat)
    show_auth_menu()