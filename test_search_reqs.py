from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    requests = []
    page.on("request", lambda r: requests.append(f"{r.method} {r.url}"))

    page.goto("http://localhost:3000/search", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)

    inp = page.locator("input[name='q']").first
    inp.fill("python")
    inp.press("Enter")
    page.wait_for_timeout(2000)

    print("Requests during search:")
    for r in requests:
        if 'search' in r or 'api' in r or '_rsc' in r:
            print(" ", r)

    browser.close()
