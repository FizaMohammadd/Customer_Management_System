import streamlit as st
import requests
import pandas as pd


API_URL = "http://127.0.0.1:8000"


# --------------------------------------------------
# PAGE TITLE
# --------------------------------------------------

st.title("💾 Customer Management System")

st.write("Manage customers using FastAPI + MySQL")


# --------------------------------------------------
# SIDEBAR MENU
# --------------------------------------------------

menu = st.sidebar.selectbox(
    "Choose an operation",
    [
        "View Customers",
        "Add Customer",
        "Update Customer",
        "Delete Customer"
    ]
)


# ==================================================
# 1. VIEW CUSTOMERS
# ==================================================

if menu == "View Customers":

    st.header("📋 Customer List")

    if st.button("🔄 Refresh Customers"):

        response = requests.get(f"{API_URL}/customers")

        if response.status_code == 200:

            customers = response.json()

            df = pd.DataFrame(customers)

            st.dataframe(
                df,
                use_container_width=True
            )

            st.success(f"{len(df)} customers fetched successfully!")

        else:

            st.error("Unable to fetch customers from FastAPI")


# ==================================================
# 2. ADD CUSTOMER
# ==================================================

elif menu == "Add Customer":

    st.header("➕ Add New Customer")

    customer_name = st.text_input("Customer Name")

    email = st.text_input("Email")

    country = st.text_input("Country")

    signup_date = st.date_input("Signup Date")

    subscription_plan = st.selectbox(
        "Subscription Plan",
        ["Basic", "Standard", "Premium"]
    )

    monthly_fee = st.number_input(
        "Monthly Fee",
        min_value=0.0
    )

    status = st.selectbox(
        "Status",
        ["Active", "Churned", "Cancelled"]
    )

    login_count = st.number_input(
        "Login Count",
        min_value=0,
        step=1
    )

    usage_hours = st.number_input(
        "Usage Hours",
        min_value=0.0
    )

    support_tickets = st.number_input(
        "Support Tickets",
        min_value=0,
        step=1
    )

    payment_failures = st.number_input(
        "Payment Failures",
        min_value=0,
        step=1
    )

    risk_score = st.number_input(
        "Risk Score",
        min_value=0,
        step=1
    )

    risk_level = st.selectbox(
        "Risk Level",
        ["Low", "Medium", "High"]
    )


    if st.button("➕ Add Customer"):

        customer_data = {

            "customer_name": customer_name,
            "email": email,
            "country": country,
            "signup_date": str(signup_date),
            "subscription_plan": subscription_plan,
            "monthly_fee": monthly_fee,
            "status": status,
            "login_count": login_count,
            "usage_hours": usage_hours,
            "support_tickets": support_tickets,
            "payment_failures": payment_failures,
            "risk_score": risk_score,
            "risk_level": risk_level
        }


        response = requests.post(
            f"{API_URL}/customers",
            json=customer_data
        )


        if response.status_code in [200, 201]:

            st.success("✅ Customer added successfully!")

            st.json(response.json())

        else:

            st.error(
                f"Failed to add customer: {response.text}"
            )


# ==================================================
# 3. UPDATE CUSTOMER
# ==================================================

elif menu == "Update Customer":

    st.header("✏️ Update Customer")

    customer_id = st.number_input(
        "Enter Customer ID",
        min_value=1,
        step=1
    )


    if st.button("🔍 Find Customer"):

        response = requests.get(
            f"{API_URL}/customers/{customer_id}"
        )


        if response.status_code == 200:

            customer = response.json()

            st.session_state["customer"] = customer

        else:

            st.error("Customer not found")


    if "customer" in st.session_state:

        customer = st.session_state["customer"]

        st.subheader("Customer Details")


        customer_name = st.text_input(
            "Customer Name",
            value=customer["customer_name"]
        )

        email = st.text_input(
            "Email",
            value=customer["email"]
        )

        country = st.text_input(
            "Country",
            value=customer["country"]
        )

        subscription_plan = st.selectbox(
            "Subscription Plan",
            ["Basic", "Standard", "Premium"],
            index=["Basic", "Standard", "Premium"].index(
                customer["subscription_plan"]
            )
        )

        monthly_fee = st.number_input(
            "Monthly Fee",
            value=float(customer["monthly_fee"])
        )

        status = st.selectbox(
            "Status",
            ["Active", "Churned", "Cancelled"],
            index=["Active", "Churned", "Cancelled"].index(
                customer["status"]
            )
        )


        if st.button("💾 Update Customer"):

            updated_data = {

                "customer_name": customer_name,
                "email": email,
                "country": country,
                "subscription_plan": subscription_plan,
                "monthly_fee": monthly_fee,
                "status": status
            }


            response = requests.put(
                f"{API_URL}/customers/{customer_id}",
                json=updated_data
            )


            if response.status_code == 200:

                st.success(
                    "✅ Customer updated successfully!"
                )

                st.json(response.json())

                del st.session_state["customer"]

            else:

                st.error(
                    f"Failed to update customer: {response.text}"
                )


# ==================================================
# 4. DELETE CUSTOMER
# ==================================================

elif menu == "Delete Customer":

    st.header("🗑️ Delete Customer")

    customer_id = st.number_input(
        "Enter Customer ID to delete",
        min_value=1,
        step=1
    )


    if st.button("🗑️ Delete Customer"):

        response = requests.delete(
            f"{API_URL}/customers/{customer_id}"
        )


        if response.status_code in [200, 204]:

            st.success(
                f"✅ Customer {customer_id} deleted successfully!"
            )

        else:

            st.error(
                f"Failed to delete customer: {response.text}"
            )