from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    console_logs = []
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on("pageerror", lambda err: console_logs.append(f"[pageerror] {err}"))

    print("Opening http://localhost:3000 ...")
    page.goto("http://localhost:3000", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    print("\n--- Console logs on home page ---")
    for log in console_logs:
        print(log)

    console_logs.clear()

    # Click on the first book card on the homepage
    book_card = page.locator("a[href*='/books/']").first
    href = book_card.get_attribute("href")
    print(f"\nClicking on home page book: {href}")
    book_card.click()
    page.wait_for_timeout(2000)

    print("Current URL:", page.url)
    print("--- Console logs after clicking book card ---")
    for log in console_logs:
        print(log)

    console_logs.clear()

    # Now go to /books
    print("\nNavigating to /books ...")
    page.goto("http://localhost:3000/books", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    print("--- Console logs on /books ---")
    for log in console_logs:
        print(log)

    console_logs.clear()

    # Click on a book on /books
    book_card = page.locator("a[href*='/books/']").first
    href = book_card.get_attribute("href")
    print(f"\nClicking on /books book: {href}")
    book_card.click()
    page.wait_for_timeout(2000)

    print("Current URL:", page.url)
    print("--- Console logs after clicking on /books ---")
    for log in console_logs:
        print(log)

    browser.close()
