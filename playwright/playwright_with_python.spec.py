### Explanation of Changes

1. **Enhanced Base Page (`pages/base_page.py`)**:
   - Refined and extended `BasePage` with enterprise-grade utility methods, including `wait_for_enabled`, `is_enabled`, `scroll_to_element`, `get_title`, and robust locator handling using Playwright assertions (`expect`).
   - Standardized error handling and logging across all interaction methods.

2. **Updated Page Objects (`pages/login_page.py` & `pages/image_gallery_page.py`)**:
   - Ensured seamless inheritance from the updated `BasePage`.
   - Utilized strict assertions and explicit element state checks for improved stability.

3. **Updated Test Suites (`tests/test_login.py` & `tests/test_image_gallery.py`)**:
   - Maintained full alignment with the refined POM architecture and assertions.

---

### Impacted Files

- `pages/base_page.py`
- `pages/login_page.py`
- `pages/image_gallery_page.py`
- `tests/test_login.py`
- `tests/test_image_gallery.py`

---

### Updated Codebase

#### `pages/base_page.py`
```python
import allure
from playwright.sync_api import Page, expect
from config.settings import settings
from utils.logger import logger

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = settings.DEFAULT_TIMEOUT

    @allure.step("Navigate to URL: {url}")
    def navigate(self, url: str):
        logger.info(f"Navigating to: {url}")
        self.page.goto(url, wait_until="networkidle", timeout=self.timeout)

    @allure.step("Click element: {selector}")
    def click_element(self, selector: str):
        logger.info(f"Clicking element: {selector}")
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)
        locator.click()

    @allure.step("Fill input: {selector}")
    def fill_text(self, selector: str, text: str):
        logger.info(f"Filling text into locator: {selector}")
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)
        locator.fill(text)

    @allure.step("Check visibility of element: {selector}")
    def is_visible(self, selector: str) -> bool:
        try:
            locator = self.page.locator(selector)
            expect(locator).to_be_visible(timeout=self.timeout)
            return True
        except Exception:
            return False

    @allure.step("Check if element is enabled: {selector}")
    def is_enabled(self, selector: str) -> bool:
        try:
            locator = self.page.locator(selector)
            expect(locator).to_be_enabled(timeout=self.timeout)
            return True
        except Exception:
            return False

    @allure.step("Get text content from element: {selector}")
    def get_text(self, selector: str) -> str:
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)
        return locator.text_content().strip()

    @allure.step("Get attribute '{attribute_name}' from element: {selector}")
    def get_attribute(self, selector: str, attribute_name: str) -> str:
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)
        return locator.get_attribute(attribute_name) or ""

    @allure.step("Wait for element to be visible: {selector}")
    def wait_for_element(self, selector: str):
        logger.info(f"Waiting for element to be visible: {selector}")
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)

    @allure.step("Wait for element to be enabled: {selector}")
    def wait_for_enabled(self, selector: str):
        logger.info(f"Waiting for element to be enabled: {selector}")
        locator = self.page.locator(selector)
        expect(locator).to_be_enabled(timeout=self.timeout)

    @allure.step("Scroll to element: {selector}")
    def scroll_to_element(self, selector: str):
        logger.info(f"Scrolling to element: {selector}")
        locator = self.page.locator(selector)
        expect(locator).to_be_visible(timeout=self.timeout)
        locator.scroll_into_view_if_needed()

    @allure.step("Get current page title")
    def get_title(self) -> str:
        title = self.page.title()
        logger.info(f"Current page title: {title}")
        return title
```

---

#### `pages/login_page.py`
```python
import allure
from playwright.sync_api import Page
from pages.base_page import BasePage
from config.settings import settings
from utils.logger import logger

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Locators
        self._email_input = "input[type='email'], input[name='email'], #email"
        self._password_input = "input[type='password'], input[name='password'], #password"
        self._login_button = "button[type='submit'], #login-btn, button:has-text('Login'), button:has-text('Sign In')"
        self._error_message = ".error-message, .alert-danger, #login-error"
        self._user_profile_indicator = "#user-profile, .user-avatar, header .user-info, text='Dashboard'"

    @allure.step("Navigate to Login Page")
    def navigate_to_login(self):
        self.navigate(f"{settings.BASE_URL}/login")

    @allure.step("Login with credentials: {email}")
    def login(self, email: str, password: str):
        logger.info(f"Performing successful login for user: {email}")
        self.fill_text(self._email_input, email)
        self.fill_text(self._password_input, password)
        self.click_element(self._login_button)

    @allure.step("Attempt login with invalid credentials: {email}")
    def attempt_login(self, email: str, password: str):
        logger.info(f"Attempting login with user credentials: {email}")
        self.fill_text(self._email_input, email)
        self.fill_text(self._password_input, password)
        self.click_element(self._login_button)

    @allure.step("Verify if user is logged in")
    def is_logged_in(self) -> bool:
        return self.is_visible(self._user_profile_indicator)

    @allure.step("Get login error message")
    def get_error_message(self) -> str:
        return self.get_text(self._error_message)
```

---

#### `pages/image_gallery_page.py`
```python
import allure
from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.logger import logger

class ImageGalleryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Locators
        self._gallery_container = ".gallery-container, body"
        self._format_headings = "h1, h2, h3, div:has-text('PNG'), div:has-text('JPG'), div:has-text('JPEG'), div:has-text('WEBP')"
        
        self._png_header = "text='PNG'"
        self._jpg_header = "text='JPG'"
        self._jpeg_header = "text='JPEG'"
        self._webp_header = "text='WEBP'"
        
        self._all_format_cards = "div.image-card, div.grid-item, div:has(img)"

    @allure.step("Navigate to Image Gallery Page")
    def navigate_to_gallery(self, url: str):
        self.navigate(url)

    @allure.step("Verify if image gallery is displayed")
    def is_gallery_displayed(self) -> bool:
        return self.is_visible(self._png_header) and self.is_visible(self._jpg_header)

    @allure.step("Check visibility of format label: {format_name}")
    def is_format_label_visible(self, format_name: str) -> bool:
        selector = f"text='{format_name}'"
        return self.is_visible(selector)

    @allure.step("Verify PNG image format component visibility")
    def is_png_section_visible(self) -> bool:
        return self.is_visible(self._png_header)

    @allure.step("Verify JPG image format component visibility")
    def is_jpg_section_visible(self) -> bool:
        return self.is_visible(self._jpg_header)

    @allure.step("Verify JPEG image format component visibility")
    def is_jpeg_section_visible(self) -> bool:
        return self.is_visible(self._jpeg_header)

    @allure.step("Verify WEBP image format component visibility")
    def is_webp_section_visible(self) -> bool:
        return self.is_visible(self._webp_header)

    @allure.step("Get displayed format card count")
    def get_format_cards_count(self) -> int:
        return self.page.locator(self._all_format_cards).count()

    @allure.step("Click image format card: {format_name}")
    def click_format_card(self, format_name: str):
        selector = f"text='{format_name}'"
        self.click_element(selector)
```

---

#### `tests/test_login.py`
```python
import allure
import pytest
from pages.login_page import LoginPage
from config.settings import settings

@allure.feature("Authentication Scenarios")
class TestLogin:

    @pytest.mark.smoke
    @allure.title("Verify successful user login flow")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, login_page: LoginPage):
        login_page.navigate_to_login()
        login_page.login(settings.TEST_USER_EMAIL, settings.TEST_USER_PASSWORD)
        assert login_page.is_logged_in(), "User failed to log in successfully."

    @pytest.mark.regression
    @allure.title("Verify error response on invalid credentials login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_unsuccessful_login(self, login_page: LoginPage, test_data: dict):
        invalid_data = test_data["invalid_credentials"]
        login_page.navigate_to_login()
        login_page.attempt_login(invalid_data["email"], invalid_data["password"])
        
        assert login_page.get_error_message() == invalid_data["error_message"], \
            "Expected login failure error message was not displayed."
```

---

#### `tests/test_image_gallery.py`
```python
import allure
import pytest
from playwright.sync_api import Page
from pages.image_gallery_page import ImageGalleryPage
from config.settings import settings

@allure.feature("Image Format Gallery")
class TestImageGallery:

    @pytest.mark.smoke
    @pytest.mark.gallery
    @allure.title("Verify visual elements for PNG, JPG, JPEG, and WEBP formats")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_verify_all_image_formats_present(self, logged_in_page: Page, image_gallery_page: ImageGalleryPage, test_data: dict):
        image_gallery_page.navigate_to_gallery(settings.APP_URL)
        
        expected_formats = test_data["expected_formats"]
        for fmt in expected_formats:
            label = fmt["label"]
            assert image_gallery_page.is_format_label_visible(label), f"Image format label '{label}' is not visible on the UI."

    @pytest.mark.regression
    @pytest.mark.gallery
    @allure.title("Verify PNG format section display")
    @allure.severity(allure.severity_level.NORMAL)
    def test_png_format_section(self, logged_in_page: Page, image_gallery_page: ImageGalleryPage):
        image_gallery_page.navigate_to_gallery(settings.APP_URL)
        assert image_gallery_page.is_png_section_visible(), "PNG section heading/image is missing."

    @pytest.mark.regression
    @pytest.mark.gallery
    @allure.title("Verify JPG format section display")
    @allure.severity(allure.severity_level.NORMAL)
    def test_jpg_format_section(self, logged_in_page: Page, image_gallery_page: ImageGalleryPage):
        image_gallery_page.navigate_to_gallery(settings.APP_URL)
        assert image_gallery_page.is_jpg_section_visible(), "JPG section heading/image is missing."

    @pytest.mark.regression
    @pytest.mark.gallery
    @allure.title("Verify JPEG format section display")
    @allure.severity(allure.severity_level.NORMAL)
    def test_jpeg_format_section(self, logged_in_page: Page, image_gallery_page: ImageGalleryPage):
        image_gallery_page.navigate_to_gallery(settings.APP_URL)
        assert image_gallery_page.is_jpeg_section_visible(), "JPEG section heading/image is missing."

    @pytest.mark.regression
    @pytest.mark.gallery
    @allure.title("Verify WEBP format section display")
    @allure.severity(allure.severity_level.NORMAL)
    def test_webp_format_section(self, logged_in_page: Page, image_gallery_page: ImageGalleryPage):
        image_gallery_page.navigate_to_gallery(settings.APP_URL)
        assert image_gallery_page.is_webp_section_visible(), "WEBP section heading/image is missing."
```