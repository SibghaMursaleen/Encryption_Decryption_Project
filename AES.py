from cryptography.fernet import Fernet
import os

# Function to load or create key
def load_key():
    if os.path.exists("secret.key"):
        with open("secret.key", "rb") as key_file:
            return key_file.read()
    else:
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)
        return key

# Load (or create) key
key = load_key()
cipher = Fernet(key)

HISTORY_FILE = "history.txt"

# Save message to history
def save_history(original, encrypted):
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write("Original: " + original + "\n")
        file.write("Encrypted: " + encrypted.decode() + "\n")
        file.write("-" * 50 + "\n")

# Main Program
print("=== Secure Message Encryption Tool ===")
print("1. Encrypt a new message")
print("2. Decrypt an old message")
print("3. View history")

choice = input("Choose an option (1/2/3): ").strip()

if choice == "1":
    # Encrypt
    message = input("\nEnter your message (text or emojis): ")
    encrypted_message = cipher.encrypt(message.encode())
    print("\n🔒 Encrypted message:")
    print(encrypted_message.decode())
    save_history(message, encrypted_message)

    # Ask if user wants to decrypt right now
    decrypt_now = input("\nDo you want to decrypt this message right now? (yes/no): ").lower()
    if decrypt_now in ["yes", "y"]:
        decrypted_message = cipher.decrypt(encrypted_message).decode()
        print("\n✅ Decrypted message:")
        print(decrypted_message)

elif choice == "2":
    # Decrypt
    encrypted_input = input("\nPaste your encrypted message: ")
    try:
        decrypted_message = cipher.decrypt(encrypted_input.encode()).decode()
        print("\n✅ Decrypted message:")
        print(decrypted_message)
    except Exception:
        print("\n❌ Error: Could not decrypt. Maybe wrong ciphertext or key mismatch.")

elif choice == "3":
    # Show history
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            print("\n📜 Message History:\n")
            print(file.read())
    else:
        print("\n📭 No history found yet.")

else:
    print("\nInvalid choice. Please run again.")
