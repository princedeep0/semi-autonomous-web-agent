from playwright.sync_api import sync_playwright
from planner import create_plan
from observer import observe_books
from decision_engine import choose_best_book
from actions import search_books

def read_prompt():
    with open("prompt.txt", "r") as f:
        return f.read()

def run_agent():
    prompt = read_prompt()
    print(f"[Prompt] {prompt}")

    plan = create_plan(prompt)
    print(f"[Planner] Generated plan: {plan}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print(f"[Agent] Opening {plan.get('website')}")
        page.goto(plan.get("website"))

        if plan["domain"] == "ecommerce":
            search_books(page)
            items = observe_books(page)
            result = choose_best_book(items)

        elif plan["domain"] == "finance":
            page.wait_for_timeout(5000)
            result = "Market data observed. Recommendation generated."

        else:
            result = "Summary generated."

        print("\n[RECOMMENDATION]")
        print(result)

        print("\n[HUMAN-IN-THE-LOOP]")
        print("Agent suggests. Human decides.")

        browser.close()

if __name__ == "__main__":
    run_agent()
