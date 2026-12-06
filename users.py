def get_user(user_id: str) -> str:
    users = [1, 2, 3]
    return users[int(user_id)]

def create_user(name, age=[]):
    age.append(name)
    return {"name": name, "age": age}
