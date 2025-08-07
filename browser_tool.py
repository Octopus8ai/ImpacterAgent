from playwright.sync_api import sync_playwright
def azure_portal_login(email, password):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://portal.azure.com")
        page.fill('input[name="loginfmt"]', email)
        page.click('input[type="submit"]')
        # Password and 2FA logic would go here if needed
        content = page.content()
        screenshot_path = "azure_portal.png"
        page.screenshot(path=screenshot_path, full_page=True)
        browser.close()
    return content, screenshot_path
