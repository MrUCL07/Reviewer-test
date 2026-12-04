def divide(a, b):
    return a / b

def average(numbers):
    return sum(numbers) / len(numbers)

def get_user(users, user_id):
    for u in users:
        if u["id"] == user_id:
            return u
    return users[0]
    
def is_prime(n: int) -> bool:
  """Returns True if n is a prime number, False otherwise."""
  if n <= 1:
    return False
  if n == 2:
    return True
  if n % 2 == 0:
    return False

  # Check odd divisors up to the square root of n
  for i in range(3, int(n**0.5) + 1, 2):
    if n % i == 0:
      return False

  return True


# Example usage
print(is_prime(11))  # True
print(is_prime(15))  # False
