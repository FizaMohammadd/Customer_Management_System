from pydantic import BaseModel
from fastapi import FastAPI
from sqlalchemy import text
from database import engine

app = FastAPI()

app=FastAPI()

class CustomerCreate(BaseModel):
    customer_name: str
    email: str
    country: str
    signup_date: str
    subscription_plan: str
    monthly_fee: float
    status: str
    login_count: int
    usage_hours: float
    support_tickets: int
    payment_failures: int

@app.get("/")
def home():
    return {"message": "Subscription Management API is running"}


@app.get("/customers")
def get_customers():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM subscription_data")
        )
        customers = result.mappings().all()

    return customers

@app.get("/customers/at-risk")
def get_at_risk_customers():

    with engine.connect() as connection:

        query = text("""
            SELECT *
            FROM subscription_data
            WHERE payment_failures >= 2
               OR login_count <= 5
               OR usage_hours < 10
               OR support_tickets >= 5
        """)

        result = connection.execute(query)
        customers = result.mappings().all()

    return customers

@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT *
                FROM subscription_data
                WHERE customer_id = :customer_id
            """),
            {"customer_id": customer_id}
        )

        customer = result.mappings().first()

    if customer is None:
        return {"message": "Customer not found"}

    return customer

    
@app.post("/customers")
def create_customer(customer: CustomerCreate):

    with engine.connect() as connection:
        query = text("""
            INSERT INTO subscription_data
            (
                customer_name,
                email,
                country,
                signup_date,
                subscription_plan,
                monthly_fee,
                status,
                login_count,
                usage_hours,
                support_tickets,
                payment_failures
            )
            VALUES
            (
                :customer_name,
                :email,
                :country,
                :signup_date,
                :subscription_plan,
                :monthly_fee,
                :status,
                :login_count,
                :usage_hours,
                :support_tickets,
                :payment_failures
            )
        """)

        connection.execute(query, {
            "customer_name": customer.customer_name,
            "email": customer.email,
            "country": customer.country,
            "signup_date": customer.signup_date,
            "subscription_plan": customer.subscription_plan,
            "monthly_fee": customer.monthly_fee,
            "status": customer.status,
            "login_count": customer.login_count,
            "usage_hours": customer.usage_hours,
            "support_tickets": customer.support_tickets,
            "payment_failures": customer.payment_failures
        })

        connection.commit()

    return {"message": "Customer created successfully"}

class CustomerUpdate(BaseModel):
    customer_name: str
    email: str
    country: str
    signup_date: str
    subscription_plan: str
    monthly_fee: float
    status: str
    login_count: int
    usage_hours: float
    support_tickets: int
    payment_failures: int
    
@app.put("/customers/{customer_id}")
def update_customer(customer_id: int, customer: CustomerUpdate):

    with engine.connect() as connection:

        query = text("""
            UPDATE subscription_data
            SET
                customer_name = :customer_name,
                email = :email,
                country = :country,
                signup_date = :signup_date,
                subscription_plan = :subscription_plan,
                monthly_fee = :monthly_fee,
                status = :status,
                login_count = :login_count,
                usage_hours = :usage_hours,
                support_tickets = :support_tickets,
                payment_failures = :payment_failures
            WHERE customer_id = :customer_id
        """)

        result = connection.execute(query, {
            "customer_id": customer_id,
            "customer_name": customer.customer_name,
            "email": customer.email,
            "country": customer.country,
            "signup_date": customer.signup_date,
            "subscription_plan": customer.subscription_plan,
            "monthly_fee": customer.monthly_fee,
            "status": customer.status,
            "login_count": customer.login_count,
            "usage_hours": customer.usage_hours,
            "support_tickets": customer.support_tickets,
            "payment_failures": customer.payment_failures
        })

        connection.commit()

    if result.rowcount == 0:
        return {"message": "Customer not found"}

    return {"message": "Customer updated successfully"}

@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):

    with engine.connect() as connection:

        query = text("""
            DELETE FROM subscription_data
            WHERE customer_id = :customer_id
        """)

        result = connection.execute(
            query,
            {"customer_id": customer_id}
        )

        connection.commit()

    if result.rowcount == 0:
        return {"message": "Customer not found"}

    return {"message": "Customer deleted successfully"}

