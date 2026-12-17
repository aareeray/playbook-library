from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # 1. Test Direct Book URL
    print("Test 1: Opening /books/dsa-patterns-crack-faang-in-3-months...")
    resp = page.goto("http://localhost:3000/books/dsa-patterns-crack-faang-in-3-months", wait_until="domcontentloaded")
    print(f"  Status: {resp.status} | Title: {page.title()}")
    assert resp.status == 200 and "DSA Patterns" in page.title()

    # 2. Test Chapter 1 Reader URL
    print("\nTest 2: Opening Chapter 1...")
    resp = page.goto("http://localhost:3000/books/dsa-patterns-crack-faang-in-3-months/the-best-and-fastest-way-to-learn-dsa-in-2026-dsa-patterns-by-iitian", wait_until="domcontentloaded")
    print(f"  Status: {resp.status} | Title: {page.title()}")
    assert resp.status == 200 and "Chapter 1" in page.title()

    # Check iframe embed
    iframe = page.locator("iframe").first
    print("  Chapter 1 Iframe Src:", iframe.get_attribute("src"))
    assert "qH2VQY48mg4" in iframe.get_attribute("src")

    # 3. Test Playlist ID query URL
    print("\nTest 3: Querying with playlist ID...")
    resp = page.goto("http://localhost:3000/?playlist=PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2", wait_until="domcontentloaded")
    print(f"  Status: {resp.status} | Title: {page.title()}")
    assert resp.status == 200 and "DSA Patterns" in page.title()

    # 4. Test clicking DSA card from homepage
    print("\nTest 4: Clicking DSA Patterns card on Homepage...")
    page.goto("http://localhost:3000/", wait_until="domcontentloaded")
    dsa_link = page.locator("a[href*='dsa-patterns']").first
    print("  Found link:", dsa_link.get_attribute("href"))
    dsa_link.click()
    page.wait_for_timeout(1000)
    print("  Navigated to:", page.url)
    assert "dsa-patterns" in page.url

    # 5. Test search filter
    print("\nTest 5: Searching for 'pratyush' on /search...")
    page.goto("http://localhost:3000/search", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)
    inp = page.locator("input[name='q'], #searchInput").first
    inp.fill("pratyush")
    inp.press("Enter")
    page.wait_for_timeout(1000)
    print("  Search query filled successfully!")

    browser.close()
    print("\nALL VERIFICATIONS PASSED 100%!")
