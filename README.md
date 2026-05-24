# RoseFund Playwright Automation Project

A robust end-to-end automation suite built with Python and Playwright to streamline user account registration, automated profile setup, and session authentication workflows on the RoseFund platform.

##  Features

- **Automated Signup Module (`rosefund_signup.py`):** Handles programmatic form injection, bypasses dynamic scroll-dependent components, fills address validation matrices, and creates personalized tribute pages.
- **Session Sign-In Module (`rosefund_signin.py`):** Independently automates authentication flows by targeting specific layout headers and handling user session redirects.
- **Fail-Safe Success Markers:** Terminal log blocks displaying dynamic runtime data, registered email strings, and redirection validation URLs upon script completion.
- **Smart Element Selection:** Robust locators optimized against structural DOM variations.

## 🛠️ Tech Stack & Prerequisites

- **Language:** Python 3.8+
- **Automation Framework:** Playwright for Python

##  Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/rosefund-playwright-automation.git](https://github.com/YOUR_GITHUB_USERNAME/rosefund-playwright-automation.git)
   cd rosefund-playwright-automation
