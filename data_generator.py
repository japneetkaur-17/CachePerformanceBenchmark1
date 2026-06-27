from faker import Faker

fake = Faker()


def generate_users(num_users):
    """
    Generate fake user data.

    Returns:
        Dictionary
        Example:
        {
            "user1": "Rahul Sharma",
            "user2": "Priya Verma"
        }
    """

    users = {}

    for i in range(1, num_users + 1):
        key = f"user{i}"
        value = fake.name()

        users[key] = value

    return users


# Testing

from redis_manager import store_users

if __name__ == "__main__":

    users = generate_users(100)

    print("Generated Users:")

    for key, value in list(users.items())[:5]:
        print(key, "->", value)

    store_users(users)