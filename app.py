import streamlit as st

# Banking კლას (same logic)
class BankingApplication:
    bank_name = 'SBI'

    def __init__(self, name, account_num, age, mobile_number, balance):
        self.name = name
        self.account_num = account_num
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"Transaction successful. Collected ₹{amount}. Remaining balance: ₹{self.balance}"
        else:
            return "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Amount deposited successfully. Total balance: ₹{self.balance}"

    def update_mob_num(self, new_num):
        self.mobile_number = new_num
        return f"Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"Total Account Balance: ₹{self.balance}"


# Streamlit UI
st.title("🏦 SBI Banking Application")

# Session state to store account
if "account" not in st.session_state:
    st.session_state.account = None

# Create Account
st.header("Create Account")
name = st.text_input("Enter Name")
acc_num = st.text_input("Enter Account Number")
age = st.number_input("Enter Age", min_value=1)
mobile = st.text_input("Enter Mobile Number")
balance = st.number_input("Enter Initial Balance", min_value=0)

if st.button("Create Account"):
    st.session_state.account = BankingApplication(name, acc_num, age, mobile, balance)
    st.success("Account Created Successfully!")

# If account exists, show operations
if st.session_state.account:
    st.header("Bank Operations")

    option = st.selectbox("Choose Operation", 
                          ["Deposit", "Withdraw", "Check Balance", "Update Mobile Number"])

    if option == "Deposit":
        amt = st.number_input("Enter amount to deposit", min_value=0)
        if st.button("Deposit"):
            result = st.session_state.account.deposit(amt)
            st.success(result)

    elif option == "Withdraw":
        amt = st.number_input("Enter amount to withdraw", min_value=0)
        if st.button("Withdraw"):
            result = st.session_state.account.withdraw(amt)
            st.success(result)

    elif option == "Check Balance":
        if st.button("Check"):
            result = st.session_state.account.check_balance()
            st.info(result)

    elif option == "Update Mobile Number":
        new_mobile = st.text_input("Enter new mobile number")
        if st.button("Update"):
            result = st.session_state.account.update_mob_num(new_mobile)
            st.success(result)