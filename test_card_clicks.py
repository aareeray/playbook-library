from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    console_logs = []
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on("pageerror", lambda err: console_logs.append(f"[pageerror] {err}"))

    print("Loading http://localhost:3000/books ...")
    page.goto("http://localhost:3000/books", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    # Let's find Card 1 link
    card1 = page.locator("a[href='/books/5-hour-python-course-complete-interview-preparation']").first
    print("Found Card 1:", card1.count())
    card1.click()
    page.wait_for_timeout(2000)

    print("After Card 1 click:")
    print("  Page URL:", page.url)
    print("  Page Title:", page.title())
    print("  Console logs:", console_logs)

    console_logs.clear()

    # Now let's try Card 3 (AI Engineer)
    page.goto("http://localhost:3000/books", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    card3 = page.locator("a[href='/books/ai-engineer-in-10-weeks-no-maths-no-statistics-crack-ai-interviews']").first
    print("\nFound Card 3:", card3.count())
    card3.click()
    page.wait_for_timeout(2000)

    print("After Card 3 click:")
    print("  Page URL:", page.url)
    print("  Page Title:", page.title())
    print("  Console logs:", console_logs)

    browser.close()
