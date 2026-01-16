from core.db_settings import execute_query

active_user:  None


def register() -> bool:
    """
    Register new users
    :return: True if success else False
    """
    username: str = input("Username: ")
    password: str = input("Password: ")

    # check email if exists or not
    # ask password twice
    query: str = "INSERT INTO users (username, password) VALUES (%s, %s)"
    params: tuple[str, str] = (username, password,)

    if execute_query(query=query, params=params):
        print("Successfully done, you can login now")
        return True
    else:
        print("Something went wrong, try again later")
        return False


def login() -> bool:
    """
    Login by email
    :return: True if success else False
    """
    username: str = input("Username: ")
    password: str = input("Password: ")

    query: str = "SELECT * FROM users WHERE username=%s AND password=%s"
    params: tuple[str, str] = (username, password,)

    user_in = execute_query(query=query, params=params, fetch="one")
    if user_in:
        global active_user
        active_user: dict = dict(user_in)
        return True
    return False
