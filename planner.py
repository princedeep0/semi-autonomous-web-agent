def create_plan(prompt: str):
    prompt = prompt.lower()

    plan = {
        "domain": None,
        "website": None,
        "actions": [],
        "output": "analysis + recommendation",
        "constraints": [
            "no login",
            "no payment",
            "no irreversible action"
        ]
    }

    if "stock" in prompt or "share" in prompt:
        plan["domain"] = "finance"
        plan["website"] = "https://finance.yahoo.com"
        plan["actions"] = [
            "open_market_page",
            "observe_gainers",
            "analyze_trend"
        ]

    elif "amazon" in prompt or "product" in prompt:
        plan["domain"] = "ecommerce"
        plan["website"] = "https://www.amazon.in"
        plan["actions"] = [
            "search_products",
            "compare_items"
        ]

    else:
        plan["domain"] = "general"
        plan["actions"] = ["browse", "summarize"]

    return plan
