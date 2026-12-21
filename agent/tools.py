from langchain.tools import tool
from data import users_data
from dotenv import load_dotenv
import logging
from objects import PurchaseItem
from datetime import date

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s "
)

@tool
def get_user_purchase_history(user: str) -> dict:
    """this tool takes the user username and returns their purchase history with
    refund eligibility already calculated. Each item includes an 'eligible_for_refund'
    field. Returns {"found": true, "purchases": {...}} on success,
    or {"found": false} when the username does not exist."""
    logging.info(f"using get_user_purchase_history tool on user: {user}")
    if users_data.get(user):
        today = date.today()
        purchases_with_eligibility = {}
        for item_name, item_data in users_data[user].items():
            purchase_date = date.fromisoformat(item_data["date"])
            days_ago = (today - purchase_date).days
            eligible = 0 <= days_ago <= 30
            purchases_with_eligibility[item_name] = {
                **item_data,
                "days_since_purchase": days_ago,
                "eligible_for_refund": eligible,
            }
        return {"found": True, "purchases": purchases_with_eligibility}
    return {"found": False}

@tool
def calculate_right_refund(user:str, items:list[PurchaseItem])-> str:
    """this tool takes a list of the items to be returned and the username and
    will return how much the refund is worth. Only items purchased within the
    last 30 days are counted toward the refund."""

    logging.info(f"using calculate_right_refund tool to get user's: {user} refund")

    if users_data.get(user):

        today = date.today()
        total_refund = 0

        for item in items:
            item_data = users_data[user].get(item.name)
            if item_data:
                purchase_date = date.fromisoformat(item_data["date"])
                days_ago = (today - purchase_date).days
                if 0 <= days_ago <= 30:
                    total_refund += item_data["price"]

        return f"the value of the refund is: {total_refund}"

    return {"status": "there was no username found"}
@tool
def issue_refund_ticket(user:str, refund_amount: int) -> str:
    """this tool will send a ticket to the right team to return the refund"""

    logging.info(f"using issue_refund_ticket for user: {user}")
    return f"a refund ticket has been issued successfully with the amount of {refund_amount}"

@tool
def get_today_date() -> str:
    """Return today's date in YYYY-MM-DD format.
    Use this to determine whether a purchase is within the 30-day refund window.
    A purchase is eligible if its date is BEFORE today and within 30 days of today.
    This tool takes no arguments.
    Only use if a user exists and an item is present for refund."""
    today = date.today()
    logging.info(f"using the date tool, today is: {today.isoformat()}")
    return f"Today's date is {today.isoformat()}. Use this date, NOT any internal assumption, to calculate how many days ago a purchase was made."
