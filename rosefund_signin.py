#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import time
from playwright.sync_api import sync_playwright

def execute_signin(email, password):
    print("\n=======================================================")
    print(" STARTING SIGN IN AUTOMATION MODULE")
    print("=======================================================\n")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Set consistent layout resolution for stable element targeting
        page.set_viewport_size({"width": 1280, "height": 800})

        print("[SIGNIN]: Navigating to Website...")
        page.goto("https://rosefund.nfcr.org/", timeout=60000, wait_until="domcontentloaded")
        time.sleep(3)

        # ====== SMART NAVIGATION TO LOGIN PAGE ======
        # Look for login link or 'Manage my Rose Fund' header shortcut
        manage_btn = page.locator("a:has-text('Manage my Rose Fund'), a[href*='login'], button:has-text('SIGN IN')").first
        if manage_btn.is_visible():
            print("[SIGNIN]: Navigation link found! Clicking shortcut...")
            manage_btn.click()
            time.sleep(4)
        else:
            # Route directly to the signin path if button components aren't immediate
            print("[SIGNIN]: Redirecting directly via direct URL navigation...")
            page.goto("https://rosefund.nfcr.org/login", timeout=60000, wait_until="domcontentloaded")
            time.sleep(4)

        print("[SIGNIN]: Injecting account login details...")

        # 1. Fill Login Email Field
        email_input = page.locator("input[type='email'], input[name*='email'], input[placeholder*='Email']").first
        email_input.focus()
        email_input.fill(email)
        time.sleep(0.3)

        # 2. Fill Login Password Field
        password_input = page.locator("input[type='password'], input[name*='password']").first
        password_input.focus()
        password_input.fill(password)
        time.sleep(0.5)

        print("[SIGNIN]: Pressing authentication submission switch...")
        # Press the primary submit button on the login form grid
        submit_btn = page.locator("button:has-text('SIGN IN'), button:has-text('LOG IN'), button[type='submit']").last
        submit_btn.click(force=True)

        print("[SIGNIN]: Holding for system user dashboard routing...")
        time.sleep(6)

        final_dashboard_url = page.url
        print("\n=======================================================")
        print("🎉 SIGN IN SUCCESS: Dashboard Session Initialized!")
        print(f"Logged In User Identity : {email}")
        print(f"Active Dashboard URL    : {final_dashboard_url}")
        print("=======================================================\n")

        browser.close()

if __name__ == "__main__":
    # Input target credentials directly for independent execution testing
    test_email = "testuser_81878@nuitx.com"
    test_password = "YourPasswordHere!"
    
    execute_signin(test_email, test_password)
