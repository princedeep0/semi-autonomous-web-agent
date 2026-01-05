def choose_best_book(books):
    print("[Decision] Evaluating best book...")

    best_book = None
    best_score = -1

    for book in books:
        rating = book.get("rating", 0)
        reviews = book.get("reviews", 0)

        # simple scoring logic
        score = (rating * 10) + (reviews / 100)

        print(
            f"[Decision] Scoring: {book['title']} "
            f"=> Score: {score:.2f}"
        )

        if score > best_score:
            best_score = score
            best_book = book

    print("[Decision] Best book selected based on score")
    return best_book
