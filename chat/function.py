from auth import registration
from core.db_settings import execute_query
from utils.printing import show_messages


def create_new_group():
    name: str = input('Group name: ')
    password: str = input("Group password: ")

    query: str = 'INSERT INTO groups (owner,name,password) VALUES (%s,%s,%s)'
    params: tuple[int, str, str] = (registration.active_user['id'], name, password)

    if execute_query(query=query, params=params):
        print(f'Group created ')
    else:
        print(f'Something went wrong,try again later')


def show_my_groups():
    query: str = """SELECT *
                    FROM groups
                    WHERE owner = %s
                    ORDER BY id DESC
                 """
    params: tuple[int] = (registration.active_user['id'],)
    my_groups = execute_query(query=query, params=params, fetch='all')

    if my_groups:
        for item in my_groups:
            item = dict(item)
            print(f"ID: {item['id']}]\tName: {item['name']}\tPassword: {item['password']}")
    else:
        print('No groups yet')


def send_message_menu(user_id: int, group_id: int):
    # show last 20 messages
    query1 = "SELECT * FROM messages WHERE group_id=%s ORDER BY created_at LIMIT 20"
    params1: tuple[int] = (group_id,)

    messages = execute_query(query=query1, params=params1, fetch="all")
    if not messages:
        print("No messages yet!")
    else:
        # show messages
        show_messages(messages=messages, user_id=user_id)

    print("Press p to send private messages.")
    print("Press q to back....")
    message = input("Enter your message: ")
    if message == "q":
        return "back_to_menu"

    elif message == "p":
        username = input("The username you want to write: ")
        query3 = "SELECT * FROM users WHERE username=%s"
        params3: tuple[str] = (username,)
        to_user = execute_query(query=query3, params=params3, fetch="one")

        if to_user:
            return private_chat(to_user["id"], group_id)
        else:
            print(f'No such username found.')
            return send_message_menu(user_id, group_id)

    elif message == " ":
        return send_message_menu(user_id, group_id)

    else:
        query2 = "INSERT INTO messages (user_id, group_id, message) VALUES (%s, %s, %s)"
        params2: tuple[int, int, str] = (user_id, group_id, message,)
        execute_query(query=query2, params=params2)
        return send_message_menu(user_id, group_id)


def private_chat(to_user_id: int, group_id: int):
    user_id = registration.active_user["id"]

    query = "SELECT * FROM private_chat WHERE user_id IN (%s,%s) AND to_user_id IN (%s,%s) ORDER BY created_at ASC LIMIT 20"
    params: tuple[int, int, int, int] = (user_id, to_user_id, to_user_id, user_id,)

    private_message = execute_query(query=query, params=params, fetch="all")
    if private_message:
        show_messages(private_message, user_id)
    else:
        print("No message")

    print("Press q to back group")
    messages = input("Enter your message: ")

    if messages == "q":
        return send_message_menu(user_id, group_id)

    elif not messages.strip():
        return private_chat(to_user_id, group_id)

    else:
        query2 = "INSERT INTO private_chat (user_id, to_user_id, message) VALUES (%s, %s, %s)"
        params2: tuple[int, int, str] = (user_id, to_user_id, messages,)
        execute_query(query=query2, params=params2)
        return private_chat(to_user_id, group_id)


def join_group():
    user_id = registration.active_user["id"]
    group_id = int(input("Group id: "))

    query1 = "SELECT * FROM groups WHERE id=%s"
    params1: tuple[int] = (group_id,)

    group = execute_query(query=query1, params=params1, fetch="one")
    if not group:
        print("Group not found")
        return join_group()

    password = input("Password: ")
    if group['password'] != password:
        print("Wrong password")
        return join_group()

    return send_message_menu(user_id=user_id, group_id=group_id)