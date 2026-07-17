import json
import random
from pathlib import Path
import streamlit as st

# --- Config and DB Initialization ---
st.set_page_config(page_title="Terminal Bank UI", page_icon="🏦", layout="centered")
DATABASE = "data.json"


def load_db():
    """Loads current bank details from json safely."""
    if Path(DATABASE).exists():
        try:
            with open(DATABASE, "r") as fs:
                return json.load(fs)
        except Exception:
            return {}
    return {}


def save_db(data):
    """Saves bank details back to json."""
    with open(DATABASE, "w") as fs:
        json.dump(data, fs, indent=4)


# Load data into memory
bank_info = load_db()

# --- Title and Header ---
st.title("🏦 Community Credit Bank")
st.markdown("---")

# --- Tabs for different features ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "🆕 Create Account",
        "💵 Deposit & Withdraw",
        "👤 Account Details",
        "✏️ Update Details",
        "❌ Close Account",
    ]
)

# ==================== TAB 1: CREATE ACCOUNT ====================
with tab1:
    st.header("Create a New Bank Account")
    with st.form("create_form", clear_on_submit=True):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=0, max_value=120, value=18)
        email = st.text_input("Email Address")
        pin = st.text_input("Set 4-Digit Security PIN", type="password", max_chars=4)

        submit_create = st.form_submit_button("Generate Account")

        if submit_create:
            if not name or not email:
                st.error("Please fill out all fields.")
            elif age < 18:
                st.error("Error: You must be at least 18 years old to open an account.")
            elif len(pin) != 4 or not pin.isdigit():
                st.error("Error: PIN must be exactly 4 numerical digits.")
            else:
                account_no = str(random.randint(10000000, 99999999))
                # Ensure account number is unique
                while account_no in bank_info:
                    account_no = str(random.randint(10000000, 99999999))

                new_account = {
                    "name": name,
                    "age": age,
                    "email": email,
                    "pin": pin,
                    "accountNo": account_no,
                    "balance": 0,
                }

                bank_info[account_no] = new_account
                save_db(bank_info)

                st.success("🎉 Account Created Successfully!")
                st.json(new_account)

# ==================== TAB 2: DEPOSIT & WITHDRAW ====================
with tab2:
    st.header("Transactions")

    action = st.radio("Choose Action", ["Deposit", "Withdraw"], horizontal=True)
    acc_num = st.text_input("Account Number", key="tx_acc")

    if action == "Deposit":
        amount = st.number_input(
            "Amount to Deposit ($)", min_value=1, step=10, key="dep_val"
        )
        if st.button("Submit Deposit"):
            if acc_num in bank_info:
                bank_info[acc_num]["balance"] += amount
                save_db(bank_info)
                st.success(
                    f"Deposited ${amount}. New Balance: ${bank_info[acc_num]['balance']}"
                )
            else:
                st.error("Account Not Found!")

    elif action == "Withdraw":
        pin_input = st.text_input("PIN", type="password", key="with_pin", max_chars=4)
        amount = st.number_input(
            "Amount to Withdraw ($)", min_value=1, step=10, key="with_val"
        )
        if st.button("Submit Withdrawal"):
            if acc_num in bank_info:
                if bank_info[acc_num]["pin"] == pin_input:
                    if amount <= bank_info[acc_num]["balance"]:
                        bank_info[acc_num]["balance"] -= amount
                        save_db(bank_info)
                        st.success(
                            f"Withdrew ${amount}. Remaining Balance: ${bank_info[acc_num]['balance']}"
                        )
                    else:
                        st.error("Insufficient Balance!")
                else:
                    st.error("Incorrect PIN!")
            else:
                st.error("Account Not Found!")

# ==================== TAB 3: DETAILS ====================
with tab3:
    st.header("Check Your Balance & Details")
    acc_num = st.text_input("Enter Your Account Number", key="det_acc")
    pin_input = st.text_input("Enter Your PIN", type="password", key="det_pin")

    if st.button("View Account Info"):
        if acc_num in bank_info:
            if bank_info[acc_num]["pin"] == pin_input:
                info = bank_info[acc_num]
                st.subheader(f"Welcome back, {info['name']}!")

                # Visualizing metrics beautifully
                col1, col2 = st.columns(2)
                col1.metric(label="Current Balance", value=f"${info['balance']}")
                col2.metric(label="Account No.", value=info["accountNo"])

                st.write("**Personal Information On Record:**")
                st.write(f"- **Email Address:** {info['email']}")
                st.write(f"- **Registered Age:** {info['age']}")
            else:
                st.error("Wrong PIN!")
        else:
            st.error("Account Not Found!")

# ==================== TAB 4: UPDATE DETAILS ====================
with tab4:
    st.header("Edit Account Settings")
    acc_num = st.text_input("Enter Your Account Number", key="up_acc")
    pin_input = st.text_input("Enter Your PIN", type="password", key="up_pin")

    if acc_num in bank_info and bank_info[acc_num]["pin"] == pin_input:
        st.info("Verified! Select fields below to update:")
        current_data = bank_info[acc_num]

        # Input elements initialized with existing record defaults
        new_name = st.text_input("Update Name", value=current_data["name"])
        new_email = st.text_input("Update Email", value=current_data["email"])
        new_pin = st.text_input(
            "Change Security PIN", value=current_data["pin"], type="password", max_chars=4
        )

        if st.button("Save Changes"):
            if len(new_pin) == 4 and new_pin.isdigit():
                bank_info[acc_num]["name"] = new_name
                bank_info[acc_num]["email"] = new_email
                bank_info[acc_num]["pin"] = new_pin
                save_db(bank_info)
                st.success("Details successfully saved and updated to data.json!")
            else:
                st.error("PIN change failed. PIN must be exactly 4 numbers.")
    elif acc_num:
        st.warning("Please enter a valid Account Number and matching PIN to unlock edits.")

# ==================== TAB 5: DELETE ACCOUNT ====================
with tab5:
    st.header("Delete Account Profile")
    st.warning(
        "Warning: Deleting an account is permanent and cannot be reversed. Any remaining funds must be manually withdrawn first."
    )

    acc_num = st.text_input("Enter Account Number to Delete", key="del_acc")
    pin_input = st.text_input("Enter PIN to Confirm", type="password", key="del_pin")

    if st.button("Permanently Delete My Account"):
        if acc_num in bank_info:
            if bank_info[acc_num]["pin"] == pin_input:
                del bank_info[acc_num]
                save_db(bank_info)
                st.success("Account successfully purged from system databases.")
            else:
                st.error("Wrong PIN!")
        else:
            st.error("Account Not Found!")