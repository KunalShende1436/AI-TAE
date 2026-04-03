# engine.py
import re

class TestExpertSystem:
    def __init__(self):
        # The Knowledge Base (Rules stored in a Dictionary)
        # Representation: Key = Requirement Keyword, Value = Expert Test Cases
        self.knowledge_base = {
            "login": [
                "Verify SSL/HTTPS encryption on the login page.", 
                "Test brute-force protection (Account lock after 5 failed attempts).", 
                "Check session timeout logic after 15 minutes of inactivity."
            ],
            "payment": [
                "Verify 3D secure authentication (OTP layer).", 
                "Check CVV field length validation (3 or 4 digits).", 
                "Test payment success redirection and transaction ID generation."
            ],
            "credit card": [
                "Validate Luhn's algorithm for card number authenticity.", 
                "Check expiry date format validation (MM/YY).", 
                "Verify card type detection logic (Visa vs Master vs Amex)."
            ],
            "search": [
                "Check search input for SQL injection safety.", 
                "Verify pagination functionality on the search results page.", 
                "Test auto-suggestion logic for relevant keywords."
            ],
            "registration": [
                "Verify email uniqueness (Check if duplicate email is allowed).", 
                "Test password strength meter (Uppercase, numbers, special characters).", 
                "Verify 'Terms & Conditions' checkbox is mandatory for signup."
            ],
            "cart": [
                "Verify item count updates correctly when adding/removing products.", 
                "Check if cart data persists after user logout/login.", 
                "Validate price calculation including taxes and shipping fees."
            ],
            "profile": [
                "Verify profile picture upload supports JPG/PNG formats.", 
                "Test password change functionality with old password verification.", 
                "Check if sensitive data (like phone number) is partially masked."
            ],
            "api": [
                "Check API response time (Should be under 200ms).", 
                "Verify JSON structure for required fields (e.g., status, message).", 
                "Test API authentication using Bearer Tokens or API Keys."
            ],
            "checkout": [
                "Verify 'Guest Checkout' functionality without account creation.", 
                "Check address validation using Pin Code/Zip Code API.", 
                "Test coupon code application and discount logic."
            ],
            "dashboard": [
                "Verify real-time data syncing for charts and graphs.", 
                "Check user role permissions (Admin vs User access levels).", 
                "Test sidebar navigation responsiveness on mobile devices."
            ]
        }

    def generate(self, user_input):
        user_input = user_input.lower()
        cases = []
        matched = False

        # Inference Engine: Matching rules against user requirements
        for key, value in self.knowledge_base.items():
            if key in user_input:
                cases.extend(value)
                matched = True
        
        # Default Logic: If no keywords match, provide smart generic tests
        if not matched:
            cases = [
                f"Generic UI: Verify '{user_input}' layout matches the wireframe.",
                "Usability: Check if the feature is accessible via Tab key (Accessibility).",
                "Performance: Ensure the element loads within a 2-second threshold.",
                "Expert Hint: This requirement is unique. Manual Business Logic testing recommended."
            ]
        
        # Remove duplicates and return
        return list(set(cases))

    def infer_form_fields(self, user_input):
        text = (user_input or "").lower()
        normalized_text = re.sub(r"[^a-z0-9\s]", " ", text)

        fields = []

        def has_phrase(phrase):
            pattern = r"\b" + re.escape(phrase) + r"\b"
            return re.search(pattern, normalized_text) is not None

        def add_field(name, field_type, label, required=True):
            if not any(item["name"] == name for item in fields):
                fields.append({
                    "name": name,
                    "type": field_type,
                    "label": label,
                    "required": required
                })

        if any(has_phrase(word) for word in ["login", "signin", "sign in"]):
            add_field("email", "email", "Email")
            add_field("password", "password", "Password")

        if any(has_phrase(word) for word in ["registration", "register", "signup", "sign up"]):
            add_field("name", "text", "Full Name")
            add_field("email", "email", "Email")
            add_field("password", "password", "Password")

        if any(has_phrase(word) for word in ["name", "username", "full name"]):
            add_field("name", "text", "Full Name")

        if any(has_phrase(word) for word in ["email", "mail"]):
            add_field("email", "email", "Email")

        if any(has_phrase(word) for word in ["password", "passcode"]):
            add_field("password", "password", "Password")

        if any(has_phrase(word) for word in ["phone", "mobile", "contact"]):
            add_field("phone", "tel", "Phone Number")

        if has_phrase("age"):
            add_field("age", "number", "Age")

        # Fallback to a common form if the requirement text is generic.
        if not fields:
            add_field("name", "text", "Full Name")
            add_field("email", "email", "Email")
            add_field("password", "password", "Password")

        return fields