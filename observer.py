def observe_books(page):
    print("[Observer] Observing book listings...")

    # 🔹 ADD THESE 3 LINES (VERY IMPORTANT)
    print("[Observer] Scrolling page to load results...")
    page.mouse.wheel(0, 2000)
    page.wait_for_timeout(3000)
    # 🔹 END CHANGE

    books = []

    results = page.locator("div.s-result-item").all()

    for item in results[:5]:  # only top 5 (enough for demo)
        try:
            title = item.locator("h2").inner_text()
        except:
            title = "Unknown Title"

        try:
            rating_text = item.locator(".a-icon-alt").inner_text()
            rating = float(rating_text.split()[0])
        except:
            rating = 0.0

        try:
            reviews_text = item.locator("span.a-size-base").inner_text()
            reviews = int(reviews_text.replace(",", ""))
        except:
            reviews = 0

        try:
            price = item.locator(".a-price-whole").inner_text()
            price = int(price.replace(",", ""))
        except:
            price = None

        book = {
            "title": title,
            "rating": rating,
            "reviews": reviews,
            "price": price
        }

        books.append(book)

        print(f"[Observer] Found: {title} | ⭐ {rating} | 📝 {reviews}")

    return books
