
import json
import random
import string
import hashlib
import hmac
import secrets

from pathlib import Path

import streamlit as st


# ==================================================
# 1. APPLICATION CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)

DATABASE = Path(__file__).parent / "data.json"

MAX_TRANSACTION = 10000


# ==================================================
# 2. DATABASE FUNCTIONS
# ==================================================

def load_data():
    """Load account information from JSON."""

    if not DATABASE.exists():
        DATABASE.write_text("[]", encoding="utf-8")
        return []

    try:
        with open(DATABASE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Database must contain a list.")

        return data

    except (json.JSONDecodeError, OSError, ValueError) as error:
        st.error(f"Unable to load database: {error}")
        return []


def save_data():
    """Save account information to JSON."""

    temp_file = DATABASE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(Bank.data, file, indent=4)

    temp_file.replace(DATABASE)


# ==================================================
# 3. PIN SECURITY FUNCTIONS
# ==================================================

def hash_pin(pin):
    """Hash a PIN using PBKDF2 and a random salt."""

    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        pin.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return f"{salt}${hashed}"


def verify_pin(pin, stored_pin):
    """Verify a PIN against its stored hash."""

    try:
        salt, original_hash = stored_pin.split("$")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            pin.encode("utf-8"),
            salt.encode("utf-8"),
            200000
        ).hex()

        return hmac.compare_digest(
            new_hash,
            original_hash
        )

    except (ValueError, AttributeError):
        # Support old accounts that stored PINs as integers.
        return str(stored_pin) == pin


# ==================================================
# 4. BANK MANAGEMENT CLASS
# ==================================================

class Bank:

    data = load_data()

    @classmethod
    def generate_account_number(cls):
        """Generate a unique account number."""

        while True:

            letters = "".join(
                random.choices(string.ascii_uppercase, k=3)
            )

            numbers = "".join(
                random.choices(string.digits, k=6)
            )

            account_number = letters + numbers

            if not any(
                account["Account No."] == account_number
                for account in cls.data
            ):
                return account_number

    @classmethod
    def find_account(cls, account_number, pin):
        """Find an account using its number and PIN."""

        account_number = account_number.strip().upper()

        for account in cls.data:

            if account["Account No."] != account_number:
                continue

            if verify_pin(pin, account["Pin"]):

                # Upgrade older accounts to hashed PINs.
                if "$" not in str(account["Pin"]):
                    account["Pin"] = hash_pin(pin)
                    save_data()

                return account

        return None

    @classmethod
    def create_account(cls, name, age, email, pin):
        """Create and save a new account."""

        account = {
            "Name": name.strip(),
            "Age": age,
            "Email": email.strip(),
            "Account No.": cls.generate_account_number(),
            "Pin": hash_pin(pin),
            "Balance": 0
        }

        cls.data.append(account)
        save_data()

        return account

    @classmethod
    def update_account(cls):
        save_data()

    @classmethod
    def delete_account(cls, account):
        cls.data.remove(account)
        save_data()


# ==================================================
# 5. SESSION STATE
# ==================================================

if "authenticated_account" not in st.session_state:
    st.session_state.authenticated_account = None

if "created_account" not in st.session_state:
    st.session_state.created_account = None


# ==================================================
# 6. CUSTOM CSS
# ==================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: ##16A34A;
    }

    .main-title {
        color: ###DC3545;
        font-size: 36px;
        font-weight: bold;
    }

    .stButton > button {
        background-color: ##16A34A;
        color: yellow;
        border-radius: 8px;
        border: none;
        padding: 10px;
    }

    .stButton > button:hover {
        background-color: ##16A34A;
        color: red;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# 7. APPLICATION HEADER
# ==================================================

st.markdown(
    '<div class="main-title">🏦 Bank Management System</div>',
    unsafe_allow_html=True
)

st.caption(
    "Manage your bank account using a simple Streamlit application."
)

st.divider()


# ==================================================
# 8. SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.title("🏦 Navigation")

    page = st.radio(
        "Select an option",
        [
            "Dashboard",
            "Create Account",
            "Deposit Money",
            "Withdraw Money",
            "Account Details",
            "Update Details",
            "Delete Account"
        ]
    )

    st.divider()

    if st.session_state.authenticated_account:

        if st.button("Logout", use_container_width=True):

            st.session_state.authenticated_account = None
            st.rerun()

    st.caption("Python + Streamlit")


# ==================================================
# 9. ACCOUNT AUTHENTICATION
# ==================================================

def account_login(form_key):
    """Authenticate a user and maintain their session."""

    account_number = st.session_state.authenticated_account

    if account_number:

        account = next(
            (
                item for item in Bank.data
                if item["Account No."] == account_number
            ),
            None
        )

        if account is not None:
            return account

        st.session_state.authenticated_account = None

    with st.form(form_key):

        account_number = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "4-digit PIN",
            type="password",
            max_chars=4
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submitted:

        if not pin.isdigit() or len(pin) != 4:

            st.error("PIN must contain exactly 4 digits.")
            return None

        account = Bank.find_account(
            account_number,
            pin
        )

        if account is None:

            st.error("Invalid account number or PIN.")
            return None

        st.session_state.authenticated_account = account[
            "Account No."
        ]

        st.rerun()

    return None


# ==================================================
# 10. DASHBOARD
# ==================================================

if page == "Dashboard":

    st.header("Dashboard")

    total_accounts = len(Bank.data)

    total_balance = sum(
        account["Balance"]
        for account in Bank.data
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Accounts",
        total_accounts
    )

    col2.metric(
        "Total Bank Balance",
        f"₹{total_balance:,.2f}"
    )

    st.divider()

    st.subheader("Welcome!")

    st.write(
        """
        Use the sidebar to manage your bank account.

        You can create an account, deposit money, withdraw money,
        view account details, update your information, or delete
        your account.
        """
    )

    st.info(
        "Create an account first if you are a new user."
    )


# ==================================================
# 11. CREATE ACCOUNT
# ==================================================

elif page == "Create Account":

    st.header("Create a New Account")

    with st.form("create_account_form"):

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=18
        )

        email = st.text_input("Email Address")

        pin = st.text_input(
            "Create a 4-digit PIN",
            type="password",
            max_chars=4
        )

        confirm_pin = st.text_input(
            "Confirm PIN",
            type="password",
            max_chars=4
        )

        submitted = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

    if submitted:

        if not name.strip():

            st.error("Please enter your name.")

        elif age < 18:

            st.error("You must be at least 18 years old.")

        elif "@" not in email or "." not in email:

            st.error("Please enter a valid email address.")

        elif not pin.isdigit() or len(pin) != 4:

            st.error("PIN must contain exactly 4 digits.")

        elif pin != confirm_pin:

            st.error("PINs do not match.")

        else:

            account = Bank.create_account(
                name,
                int(age),
                email,
                pin
            )

            st.session_state.created_account = account[
                "Account No."
            ]

            st.success("Account created successfully!")

    if st.session_state.created_account:

        account_number = st.session_state.created_account

        account = next(
            (
                item for item in Bank.data
                if item["Account No."] == account_number
            ),
            None
        )

        if account:

            st.subheader("Your Account Information")

            st.write(f"Name: {account['Name']}")

            st.write(
                f"Account Number: {account['Account No.']}"
            )

            st.write(
                f"Initial Balance: ₹{account['Balance']:.2f}"
            )

            st.warning(
                "Please save your account number. "
                "You will need it to access your account."
            )


# ==================================================
# 12. DEPOSIT MONEY
# ==================================================

elif page == "Deposit Money":

    st.header("Deposit Money")

    account = account_login("deposit_login")

    if account:

        st.success(f"Welcome, {account['Name']}!")

        st.metric(
            "Current Balance",
            f"₹{account['Balance']:,.2f}"
        )

        with st.form("deposit_form"):

            amount = st.number_input(
                "Deposit Amount (₹)",
                min_value=1,
                max_value=MAX_TRANSACTION,
                value=100,
                step=100
            )

            deposit = st.form_submit_button(
                "Deposit Money",
                use_container_width=True
            )

        if deposit:

            account["Balance"] += amount

            Bank.update_account()

            st.success(
                f"₹{amount:,.2f} deposited successfully!"
            )

            st.metric(
                "Updated Balance",
                f"₹{account['Balance']:,.2f}"
            )


# ==================================================
# 13. WITHDRAW MONEY
# ==================================================

elif page == "Withdraw Money":

    st.header("Withdraw Money")

    account = account_login("withdraw_login")

    if account:

        st.success(f"Welcome, {account['Name']}!")

        st.metric(
            "Available Balance",
            f"₹{account['Balance']:,.2f}"
        )

        with st.form("withdraw_form"):

            amount = st.number_input(
                "Withdrawal Amount (₹)",
                min_value=1,
                max_value=MAX_TRANSACTION,
                value=100,
                step=100
            )

            withdraw = st.form_submit_button(
                "Withdraw Money",
                use_container_width=True
            )

        if withdraw:

            if amount > account["Balance"]:

                st.error("Insufficient balance.")

            else:

                account["Balance"] -= amount

                Bank.update_account()

                st.success(
                    f"₹{amount:,.2f} withdrawn successfully!"
                )

                st.metric(
                    "Updated Balance",
                    f"₹{account['Balance']:,.2f}"
                )


# ==================================================
# 14. ACCOUNT DETAILS
# ==================================================

elif page == "Account Details":

    st.header("Account Details")

    account = account_login("details_login")

    if account:

        st.subheader("Your Account Information")

        col1, col2 = st.columns(2)

        with col1:

            st.write(f"**Name:** {account['Name']}")

            st.write(f"**Age:** {account['Age']}")

            st.write(f"**Email:** {account['Email']}")

        with col2:

            st.write(
                f"**Account Number:** {account['Account No.']}"
            )

            st.write(
                f"**Balance:** ₹{account['Balance']:,.2f}"
            )

        st.caption("Your PIN is hidden for security.")


# ==================================================
# 15. UPDATE ACCOUNT DETAILS
# ==================================================

elif page == "Update Details":

    st.header("Update Account Details")

    account = account_login("update_login")

    if account:

        st.info(
            "You can update your name, email, and PIN. "
            "Age, account number, and balance cannot be changed."
        )

        with st.form("update_form"):

            new_name = st.text_input(
                "New Name",
                value=account["Name"]
            )

            new_email = st.text_input(
                "New Email",
                value=account["Email"]
            )

            new_pin = st.text_input(
                "New PIN (leave empty to keep current PIN)",
                type="password",
                max_chars=4
            )

            confirm_pin = st.text_input(
                "Confirm New PIN",
                type="password",
                max_chars=4
            )

            update = st.form_submit_button(
                "Update Details",
                use_container_width=True
            )

        if update:

            if not new_name.strip():

                st.error("Name cannot be empty.")

            elif "@" not in new_email or "." not in new_email:

                st.error("Please enter a valid email address.")

            elif new_pin and (
                not new_pin.isdigit() or len(new_pin) != 4
            ):

                st.error("New PIN must contain exactly 4 digits.")

            elif new_pin and new_pin != confirm_pin:

                st.error("New PINs do not match.")

            else:

                account["Name"] = new_name.strip()
                account["Email"] = new_email.strip()

                if new_pin:
                    account["Pin"] = hash_pin(new_pin)

                Bank.update_account()

                st.success(
                    "Your details have been updated successfully!"
                )


# ==================================================
# 16. DELETE ACCOUNT
# ==================================================

elif page == "Delete Account":

    st.header("Delete Account")

    st.warning(
        "Deleting your account is permanent and cannot be undone."
    )

    account = account_login("delete_login")

    if account:

        st.write(f"**Name:** {account['Name']}")

        st.write(
            f"**Account Number:** {account['Account No.']}"
        )

        st.write(
            f"**Current Balance:** ₹{account['Balance']:,.2f}"
        )

        if account["Balance"] > 0:

            st.error(
                "You must withdraw your remaining balance "
                "before deleting your account."
            )

        else:

            confirm = st.checkbox(
                "I understand that my account will be permanently deleted."
            )

            if st.button(
                "Delete Account Permanently",
                disabled=not confirm,
                type="primary"
            ):

                Bank.delete_account(account)

                st.session_state.authenticated_account = None

                st.success(
                    "Your account has been deleted successfully."
                )

                st.rerun()
