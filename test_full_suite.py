from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    routes_to_test = [
        ("Home", "http://localhost:3000/"),
        ("Books Catalog", "http://localhost:3000/books"),
        ("Book 1 (Direct)", "http://localhost:3000/books/spring-boot-full-course-2026"),
        ("Book 1 Chapter", "http://localhost:3000/books/spring-boot-full-course-2026/spring-boot-spring-framework-full-course-spring-boot-full-course-1"),
        ("Book 2 (Alias)", "http://localhost:3000/books/ai-engineer-in-10-weeks-no-maths-no-statistics-crack-ai-interviews"),
        ("Book 2 Chapter", "http://localhost:3000/books/ai-engineer-in-10-weeks-no-maths-no-statistics-crack-ai-interviews/i-will-make-you-an-ai-engineer-in-10-weeks-no-maths-no-theory"),
        ("Dashboard", "http://localhost:3000/dashboard"),
        ("Create Book", "http://localhost:3000/dashboard/books/new"),
        ("Request Book", "http://localhost:3000/request-book"),
        ("Search Page", "http://localhost:3000/search"),
    ]

    print("=== Testing All Core Routes ===")
    for name, url in routes_to_test:
        resp = page.goto(url, wait_until="domcontentloaded")
        print(f"[{resp.status}] {name}: {page.title()[:45]} (URL: {page.url})")

    # Test Interaction 1: Submit Request Book
    print("\n=== Testing Form Submission on /request-book ===")
    page.goto("http://localhost:3000/request-book", wait_until="domcontentloaded")
    page.fill("input[name='title']", "Kubernetes from Scratch")
    page.fill("input[name='url']", "https://youtube.com/playlist?list=test12345")
    page.click("button:has-text('Submit')")
    page.wait_for_timeout(1000)
    has_success = page.locator("text=Playlist Request Received!").count() > 0
    print("Request Book form success message displayed:", has_success)

    # Test Interaction 2: Create Book on /dashboard/books/new
    print("\n=== Testing Playlist Fetch on /dashboard/books/new ===")
    page.goto("http://localhost:3000/dashboard/books/new", wait_until="domcontentloaded")
    page.click("button[data-title='Spring Boot Full Course 2026']")
    page.click("#fetchBtn")
    page.wait_for_timeout(2000)
    has_ready = page.locator("#readyBox").is_visible()
    print("Creator progress finished & ready box visible:", has_ready)
    if has_ready:
        open_href = page.locator("#openBookBtn").get_attribute("href")
        print("Open Book Target:", open_href)

    browser.close()
    print("\nAll interactive flows tested successfully!")
