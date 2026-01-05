def search_books(page):
    print("[Action] Waiting for search box...")

    page.wait_for_selector("#twotabsearchtextbox")

    print("[Action] Searching for AFCAT exam books")
    page.fill("#twotabsearchtextbox", "AFCAT exam books")
    page.press("#twotabsearchtextbox", "Enter")

    page.wait_for_timeout(5000)
    print("[Action] Search results loaded")
