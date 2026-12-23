def divide(a, b):
    return a / b

def average(numbers):
    return sum(numbers) / len(numbers)

def get_user(users, user_id):
    for u in users:
        if u["id"] == user_id:
            return u
    return users[0]
    
def multiply(a, b):
    return a * b
