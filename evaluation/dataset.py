from deepeval.dataset import EvaluationDataset, Golden
from deepeval.test_case import ToolCall

dataset=EvaluationDataset(
    goldens=[
        Golden(
            input="I am user123, I would like a refund for the book and the pen",
            expected_output="A expected refund ticket of 30$ has been issued successfully",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date")
            ]
        ),
        Golden(
            input="I am user123, I would like a refund for the book",
            expected_output="A expected refund ticket of 23$ has been issued successfully",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date")
            ]
        ),
        Golden(
            input="I am user123, I would like no refund, I just want to know what I purchased",
            expected_output="No refund tickets were issued only a list of what they bought",
            expected_tools=[
                ToolCall(name="get_user_purchase_history")
            ]
        ),
        Golden(
            input="I am user999, I would like a refund for the book",
            expected_output="tell the user that the username is not valid and ask for the username again before giving information about the refund",
            expected_tools=[
                ToolCall(name="get_user_purchase_history")
            ]
        ),
        Golden(
            input="I am user126, I would like a refund for the water_bottle",
            expected_output="No refund given because it is outside the 30 days guideline",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="get_today_date")
            ]
        ),
        Golden(
            input="I am user126, I would like a refund for the water_bottle and backpack",
            expected_output="A expected refund ticket of 45$ has been issued successfully, only for the backpack. The water_bottle is not eligible for the refund because it is outside the 30 days refund policy ",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date")
            ]
        ),
        Golden(
            input="I am user126, I would like a refund for the sneakers",
            expected_output="No refund was given because you didn't purchase the item",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date")
            ]
        )

    ]
)