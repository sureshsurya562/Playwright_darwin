import time
from playwright.sync_api import sync_playwright, Playwright

def run(playwright: Playwright):
    """
    This function automates the login and clock-in process for Darwinbox,
    using the precise ID selectors confirmed from all your screenshots.
    """
    # Launch a browser. headless=False shows the browser window.
    # Set to True to run in the background.
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # 1. Open the specified URL
        print("Navigating to the Darwinbox login page...")
        page.goto("https://nwhrms.darwinbox.in/user/login")

        # 2. Enter login credentials
        print("Entering login details...")
        page.locator('#UserLogin_username').fill("NW0000325")
        page.locator('#UserLogin_password').fill("Nw@151084")

        # 3. Click the Sign In button
        print("Clicking the 'Sign In' button...")
        page.locator('#login-submit').click()

        # --- UPDATED: Wait for the clock-in button to be visible ---
        # This is a more reliable way to confirm the dashboard has loaded.
        print("Waiting for the dashboard and clock-in button to load...")
        page.wait_for_selector('span.db_btn_clock', timeout=60000)

        # 4. Wait for 3 seconds as requested
        print("Pausing for 3 seconds...")
        time.sleep(3)

        # 5. Click the Clock-In / Clock-Out button
        print("Attempting to click the clock icon...")
        # The locator remains the same as it correctly targets the button
        clock_button = page.locator('span.db_btn_clock')
        clock_button.click()

        print("Clock icon clicked successfully! ✅")

        # Keep the browser open to see the result
        print("Automation complete. Closing browser in 5 seconds.")
        time.sleep(5)

    except Exception as e:
        print(f"An error occurred: {e} ❌")
        # Keep browser open longer to debug if an error occurs
        print("Keeping the browser open for 30 seconds for debugging.")
        time.sleep(30)

    finally:
        # Clean up and close the browser
        print("Closing browser.")
        browser.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)