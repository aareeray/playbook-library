from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto("http://localhost:3000/search", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)

    # Type in search
    search_input = page.locator("#searchInput")
    search_input.fill("python")
    page.wait_for_timeout(1000)

    # Check results
    results = page.locator("#booksGrid a[href*='/books/']").all()
    print("Search results for 'python':", len(results))
    for r in results[:4]:
        print("  Result href:", r.get_attribute("href"), "| Text:", r.inner_text().strip())

    browser.close()
