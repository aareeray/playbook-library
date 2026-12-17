from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    print("Navigating to http://localhost:3000/search ...")
    page.goto("http://localhost:3000/search", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)

    # Type in search
    search_input = page.locator("input[name='q']").first
    print("Found search input:", search_input.count())
    search_input.fill("python")
    page.wait_for_timeout(1500)

    # Check results
    results = page.locator("a[href*='/books/']").all()
    print("Search results for 'python':", len(results))
    for r in results[:5]:
        print("  Result:", r.get_attribute("href"), "Text:", r.inner_text()[:40].replace('\n', ' '))

    browser.close()
