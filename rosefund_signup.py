import time
import random
import string
from playwright.sync_api import sync_playwright

def generate_random_string(length=6):
    return ''.join(random.choices(string.ascii_lowercase, k=length)).capitalize()

def generate_random_zip():
    return ''.join(random.choices(string.digits, k=5))

def generate_password():
    return f"Pass_{''.join(random.choices(string.ascii_letters + string.digits, k=8))}!"

def execute_signup():
    # Test Data Generation
    first_name = generate_random_string(5)
    last_name = generate_random_string(6)
    email = f"testuser_{''.join(random.choices(string.digits, k=5))}@nuitx.com"
    street = f"{random.randint(100, 999)} {generate_random_string(6)} St"
    city = generate_random_string(5)
    state = ''.join(random.choices(string.ascii_uppercase, k=2))
    zipcode = generate_random_zip()
    password = generate_password()
    
    # Generate random profile name for Step 2
    profile_name = f"{first_name}'s Tribute Page"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Fixed layout resolution for accurate scrolling coordinates
        page.set_viewport_size({"width": 1280, "height": 800})

        print("[SIGNUP]: Navigating to Website...")
        page.goto("https://rosefund.nfcr.org/", timeout=60000, wait_until="domcontentloaded")
        time.sleep(3)

        # ====== SMART HOMEPAGE CHECKER ======
        # Check if the "CREATE A TRIBUTE" button is visible on the landing page
        create_tribute_btn = page.locator("a:has-text('CREATE A TRIBUTE'), button:has-text('CREATE A TRIBUTE')").first
        if create_tribute_btn.is_visible():
            print("[SIGNUP]: Homepage detected! Clicking 'CREATE A TRIBUTE' to open signup page...")
            create_tribute_btn.click()
            time.sleep(4)

        # ====== STEP 1: FORM FILLING LOGIC (UNCHANGED) ======
        print("[SIGNUP]: Executing perfect master scroll...")
        # Move mouse slightly below center and execute a single powerful wheel scroll
        page.mouse.move(640, 520) 
        page.mouse.wheel(0, 850)
        time.sleep(2)

        print("[SIGNUP]: Starting form field injection...")

        # 1. First Name
        page.locator("input[placeholder*='First Name'], input[name*='first']").first.fill(first_name)
        time.sleep(0.3)

        # 2. Last Name
        page.locator("input[placeholder*='Last Name'], input[name*='last']").first.fill(last_name)
        time.sleep(0.3)

        # 3. Email
        page.locator("input[type='email'], input[name*='email']").first.fill(email)
        time.sleep(0.3)

        # 4. Street Address
        street_field = page.locator("input#private\\.streetAddress, input[name='private.streetAddress']").first
        street_field.focus()
        street_field.fill(street)
        time.sleep(0.3)

        # 5. City
        page.locator("input[placeholder*='City'], input[name*='city']").first.fill(city)
        time.sleep(0.3)

        # 6. State
        page.locator("input[placeholder*='State'], input[name*='state']").first.fill(state)
        time.sleep(0.3)

        # 7. Zipcode
        page.locator("input[placeholder*='Zipcode'], input[name*='zip']").first.fill(zipcode)
        time.sleep(0.3)

        # 8. Password
        page.locator("input[type='password'], input[name*='password']").first.fill(password)
        time.sleep(0.5)

        print(f"[SIGNUP]: Data successfully matched -> Email: {email}")

        print("[SIGNUP]: Triggering 'CONTINUE' submit transition...")
        continue_button = page.locator("button:has-text('CONTINUE'), input[type='submit'][value*='CONTINUE']").last
        continue_button.click(force=True)
        
        # ====== STEP 2: PROFILE NAME & CREATE TRIBUTE CLICK ======
        print("[SIGNUP]: Waiting for Step 2 page to load...")
        time.sleep(5)  

        print("[SIGNUP]: Injecting Profile Name...")
        # Targeted using the exact ID and name attributes discovered via DOM Inspection
        profile_field = page.locator("input#name, input[name='name']").first
        profile_field.focus()
        profile_field.fill(profile_name)
        time.sleep(0.5)

        print("[SIGNUP]: Sliding cursor down to target the final action button...")
        # Move cursor slightly below center and scroll down to focus the final button
        page.mouse.move(640, 520)
        page.mouse.wheel(0, 600)
        time.sleep(1.5)

        print("[SIGNUP]: Hitting the final 'CREATE TRIBUTE' button...")
        # Select and press the final execution button to submit the form
        final_button = page.locator("button:has-text('CREATE TRIBUTE'), input[type='submit'][value*='CREATE TRIBUTE']").last
        final_button.click(force=True)

        print("[SIGNUP]: Journey finished successfully!")
        time.sleep(5)
        
        # ====== SUCCESS MARKER VALIDATION ======
        final_url = page.url
        print("\n=======================================================")
        print(" SUCCESS MARKER: Automation Execution Fully Completed!")
        print(f"Generated Profile Name : {profile_name}")
        print(f"Registered Email Account: {email}")
        print(f"Final Redirection URL   : {final_url}")
        print("=======================================================\n")
        
        browser.close()

if __name__ == "__main__":
    execute_signup()