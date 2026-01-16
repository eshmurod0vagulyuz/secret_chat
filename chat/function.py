from auth.registration import active_user

def create_new_group():
    if not active_user:
        print("No active user")
        return False

    name = input("Group name: ")
    password = input("Group password: ")

    query = "INSERT INTO groups (owner,name,password) VALUES (%s, %s, %s)"
    params= (active_user["id"],name, password,)

    if exicute_query(query=query, params=params):
        print("Group created successfully")
        return True
    else:
        print("Group creation failed")
        return False


def show_my_groups():
    # user_id = active_user["id"]
    # if not active_user:
    #     print("No active user")
    #     return False
    # user_id = active_user["id"]
    # query = "SELECT * FROM groups WHERE owner=%s ORDER BY created_at DESC"
    pass
def join_group():
    pass


