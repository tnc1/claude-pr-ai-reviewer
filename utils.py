import subprocess
import pickle
import hashlib

def run_command(user_input):
    # Run a shell command with user input
    result = subprocess.run(f"echo {user_input}", shell=True, capture_output=True)
    return result.stdout.decode()

def load_user_data(data_bytes):
    # Deserialize user-provided data
    return pickle.loads(data_bytes)

def hash_password(password):
    # Hash a password for storage
    return hashlib.md5(password.encode()).hexdigest()

def get_user(db, user_id):
    # Fetch user from database
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)

def read_file(filename):
    # Read file contents without size check
    with open(filename, "r") as f:
        return f.read()
