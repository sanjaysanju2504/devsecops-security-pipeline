import pickle

def login(user_id):
    query = f"SELECT * FROM users WHERE id={user_id}"
    return query

def load_data(data):
    return pickle.loads(data)

password = "admin123"
print("testing security pipeline")
