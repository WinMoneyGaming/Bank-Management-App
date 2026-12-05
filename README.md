# 🏦 Bank Management System | Python & Streamlit

A modern and interactive **Bank Management System** developed using Python and Streamlit. This application simulates basic banking operations through a user-friendly web interface.

The project demonstrates practical implementation of Object-Oriented Programming (OOP), JSON file handling, account management, authentication and transaction processing.

## 🚀 Project Overview

The Bank Management System allows users to create and manage bank accounts, deposit money, withdraw funds, view account details and update their personal information.

It uses JSON as a local data storage mechanism to maintain account information between application sessions.

## ✨ Features

- 📝 **Create Bank Account:** Register a new account with personal details.
- 🆔 **Unique Account Number:** Automatically generate account numbers.
- 🔐 **PIN Authentication:** Authenticate users before performing account operations.
- 💰 **Deposit Money:** Add money to an existing account.
- 💸 **Withdraw Money:** Withdraw money with balance validation.
- 👤 **View Account Details:** Access account information and available balance.
- ✏️ **Update Account Information:** Modify personal details and PIN.
- 🗑️ **Delete Account:** Remove an account from the system.
- 💾 **JSON Data Storage:** Store account information locally.
- 🎨 **Interactive Frontend:** Attractive and user-friendly Streamlit interface.
- ⚡ **Input Validation:** Handle invalid inputs and transaction errors.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application frontend |
| JSON | Data storage and management |
| OOP | Application architecture and code organization |
| pathlib | File and directory handling |
| Random | Account number generation |
| String | Character generation and account identifiers |

## 📂 Project Structure

```text
Bank-Management-App/
│
├── app.py
├── bank.py
├── data.json
├── requirements.txt
└── README.md
```

*Note: Update the filenames according to your actual GitHub repository structure.*

## ⚙️ Installation and Setup

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/WinMoneyGaming/Bank-Management-App.git
```

### 2. Navigate to the Project Folder

```bash
cd Bank-Management-App
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Required Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install streamlit
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

**Local URL:**

```text
http://localhost:8501
```

## 🏦 Application Modules

### 1. Create Account

Users can create a new bank account by providing the required personal information.

- Name
- Age
- Email
- PIN

The system generates a unique account number for the new account.

### 2. Deposit Money

Users can deposit money into their accounts after successful PIN authentication.

The application validates the deposit amount and updates the account balance.

### 3. Withdraw Money

Users can withdraw money after providing their account credentials.

The system checks the available balance before processing the withdrawal.

### 4. View Account Details

Users can access their account information and current balance after authentication.

### 5. Update Account Information

Users can update their existing account details, including supported personal information and PIN.

### 6. Delete Account

Users can delete their bank account after completing the required authentication and confirmation process.

## 💾 Data Storage

The application uses a JSON file (`data.json`) to store account information.

JSON provides a simple way to save and retrieve structured data without requiring an external database.

Example JSON structure:

```json
[
    {
        "name": "Example User",
        "age": 25,
        "email": "example@email.com",
        "account_number": "ABC123",
        "balance": 5000
    }
]
```

*The actual JSON keys and structure may differ depending on the implementation.*

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python Object-Oriented Programming (OOP).
- Classes, objects and class methods.
- Encapsulation and data management.
- JSON file handling.
- CRUD operations (Create, Read, Update and Delete).
- PIN-based authentication.
- Exception handling and input validation.
- Building interactive applications using Streamlit.
- Managing persistent application data.
- Developing practical Python projects.

## 🔮 Future Improvements

- Add transaction history.
- Generate downloadable account statements.
- Implement stronger PIN hashing and authentication.
- Add an administrator dashboard.
- Integrate SQLite or MySQL database.
- Add money transfer functionality.
- Introduce transaction notifications.
- Add account activity analytics.
- Improve security and access control.

## 🔐 Important Security Disclaimer

This project is developed for educational and demonstration purposes only.

It is not a production-ready banking system and must not be used for real financial transactions or sensitive customer information.

JSON-based storage and basic PIN authentication do not provide the security, reliability or data protection required by real banking applications.

## 👨‍💻 Developer

**Ravinder Verma**

MCA – Artificial Intelligence and Machine Learning

- **GitHub:** https://github.com/WinMoneyGaming/
- **Project Repository:** https://github.com/WinMoneyGaming/Bank-Management-App
- **LinkedIn:** https://www.linkedin.com/in/ravinder-verma-01854742a/

## ⭐ Support

If you find this project useful, please consider giving it a ⭐ on GitHub.

---

**Built with ❤️ using Python, OOP and Streamlit.**
