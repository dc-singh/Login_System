# 🔐 Secure Login System (Python)

A console-based authentication system built using Python that demonstrates **custom exception handling**, **login validation**, and **account lock mechanism** after multiple failed attempts.

This project simulates real-world backend login logic at a basic level.

---

## 🚀 Features

- Username and password authentication  
- Custom error handling using `raise` and `try-except`  
- Separate validation for username and password  
- Maximum login attempt limit (3 attempts)  
- Automatic account lock after failed attempts  
- Displays remaining attempts to user  
- Prevents program crash on invalid input  

---

## 🛠 Technologies Used

- Python 3  
- Exception Handling (`try-except`)  
- Custom Error Raising (`raise`)  
- Control Flow Logic  

---

## 📋 How It Works

1. User enters username  
2. System checks if username is valid  
3. User enters password  
4. System verifies password  
5. If credentials are correct → Login Successful  
6. If credentials are wrong → Error message displayed  
7. After 3 failed attempts → Account is locked automatically  

---

## ▶ How To Run

1. Make sure Python is installed on your system  
2. Save the program file (example: `login_system.py`)  
3. Open terminal or command prompt  
4. Run the program:

```bash
python login_system.py
