import hashlib

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = self._encrypt_password(password)
        self.online = False

    def _encrypt_password(self, password):
        # Simple password encryption using SHA-256 hash
        return hashlib.sha256(password.encode()).hexdigest()

    def authenticate(self, password):
        # Compare the provided password hash with the stored hash
        return self.password == self._encrypt_password(password)

class Message:
    def __init__(self, sender, receiver, content):
        self.sender = sender
        self.receiver = receiver
        self.content = content

class ChatApplication:
    def __init__(self):
        self.users = {}
        self.messages = []

    def register_user(self, username, password):
        if username in self.users:
            print("Username already exists. Please choose another one.")
            return
        self.users[username] = User(username, password)
        print("User registered successfully.")

    def login(self, username, password):
        if username not in self.users:
            print("User does not exist.")
            return False
        user = self.users[username]
        if user.authenticate(password):
            user.online = True
            print("Login successful.")
            return True
        else:
            print("Incorrect password.")
            return False

    def send_message(self, sender, receiver, content):
        if sender not in self.users or receiver not in self.users:
            print("Invalid sender or receiver.")
            return
        message = Message(sender, receiver, content)
        self.messages.append(message)
        print("Message sent successfully.")

    def view_message_history(self, username):
        print("Message history:")
        for message in self.messages:
            if message.sender == username or message.receiver == username:
                print(f"{message.sender} -> {message.receiver}: {message.content}")

    def display_online_status(self):
        print("Online status:")
        for username, user in self.users.items():
            print(f"{username}: {'Online' if user.online else 'Offline'}")

# Example usage
chat_app = ChatApplication()

# Register users
chat_app.register_user("user1", "password1")
chat_app.register_user("user2", "password2")

# Login
chat_app.login("user1", "password1")
chat_app.login("user2", "password2")

# Send messages
chat_app.send_message("user1", "user2", "Hello!")
chat_app.send_message("user2", "user1", "Hi there!")

# View message history
chat_app.view_message_history("user1")

# Display online status
chat_app.display_online_status()
