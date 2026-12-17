from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    pending = {}
    def on_req(r):
        pending[r.url] = r
    def on_resp(r):
        pending.pop(r.url, None)
    def on_fail(r):
        pending.pop(r.url, None)

    page.on("request", on_req)
    page.on("response", on_resp)
    page.on("requestfailed", on_fail)

    print("Navigating to /search...")
    page.goto("http://localhost:3000/search", wait_until="commit")
    page.wait_for_timeout(3000)

    print(f"Pending requests after 3s ({len(pending)}):")
    for url in list(pending.keys())[:10]:
        print("  Pending:", url)

    # Check if #searchInput exists right now in DOM
    el = page.locator("#searchInput")
    print("#searchInput count:", el.count())
    if el.count() > 0:
        print("#searchInput visible:", el.is_visible())
        print("#searchInput value:", el.input_value())

    browser.close()
