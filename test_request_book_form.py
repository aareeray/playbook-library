from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    network_requests = []
    page.on("request", lambda req: network_requests.append(f"{req.method} {req.url}"))

    page.goto("http://localhost:3000/request-book", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)

    # Fill form
    page.fill("input[name='title']", "Test YouTube Book")
    page.fill("input[name='url']", "https://www.youtube.com/playlist?list=PL12345")
    page.fill("input[name='userName']", "Tester")
    page.fill("input[name='userEmail']", "tester@example.com")

    # Click Submit
    submit_btn = page.locator("button:has-text('Submit')").first
    print("Clicking submit button...")
    submit_btn.click()
    page.wait_for_timeout(2000)

    print("\nNetwork requests during form submit:")
    for r in network_requests[-10:]:
        print(" ", r)

    browser.close()
