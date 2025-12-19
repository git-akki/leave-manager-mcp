from mcp.server.fastmcp import FastMCP
from typing import List

# -----------------------------
# Mock Database
# -----------------------------
employee_leaves = {
    "E001": {"balance": 18, "history": ["2024-12-25", "2025-01-01"]},
    "E002": {"balance": 20, "history": []}
}

# -----------------------------
# MCP Server
# -----------------------------
mcp = FastMCP("LeaveManager")

# -----------------------------
# MCP TOOLS
# -----------------------------
@mcp.tool()
def get_leave_balance(employee_id: str) -> str:
    """Return remaining leave balance for an employee"""
    data = employee_leaves.get(employee_id)
    if not data:
        return "Employee ID not found."
    return f"{employee_id} has {data['balance']} leave days remaining."


@mcp.tool()
def apply_leave(employee_id: str, leave_dates: List[str]) -> str:
    """Apply leave for specific dates"""
    if employee_id not in employee_leaves:
        return "Employee ID not found."

    requested_days = len(leave_dates)
    available = employee_leaves[employee_id]["balance"]

    if requested_days > available:
        return (
            f"Insufficient balance. Requested {requested_days}, "
            f"available {available}."
        )

    employee_leaves[employee_id]["balance"] -= requested_days
    employee_leaves[employee_id]["history"].extend(leave_dates)

    return (
        f"Leave approved for {requested_days} day(s). "
        f"Remaining balance: {employee_leaves[employee_id]['balance']}."
    )


@mcp.tool()
def get_leave_history(employee_id: str) -> str:
    """Return leave history for an employee"""
    data = employee_leaves.get(employee_id)
    if not data:
        return "Employee ID not found."

    history = ", ".join(data["history"]) if data["history"] else "No leaves taken."
    return f"Leave history for {employee_id}: {history}"


# -----------------------------
# MCP RESOURCE
# -----------------------------
@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Personalized greeting"""
    return f"Hello {name}! How can I help you with leave management today?"


# -----------------------------
# MCP ENTRY POINT (CRITICAL)
# -----------------------------
if __name__ == "__main__":
    mcp.run()
