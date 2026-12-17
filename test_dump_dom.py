from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto("http://localhost:3000/search", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    html = page.content()
    with open("C:/Users/letsm/Downloads/game/playbook-library/rendered_search.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("Saved rendered DOM. Length:", len(html))
    print("Has searchInput in rendered DOM?", "searchInput" in html)
    print("Has booksGrid in rendered DOM?", "booksGrid" in html)

    browser.close()
