class LoginLocators:
    LOGIN_TITLE = "div.login-form h2:has-text('Login to your account')"
    EMAIL_INPUT = "input[data-qa='login-email']"
    PASSWORD_INPUT = "input[data-qa='login-password']"
    LOGIN_BUTTON = "button[data-qa='login-button']"
    ERROR_MESSAGE = "form[action='/login'] p"
    SIGNUP_TITLE = "div.signup-form h2:has-text('New User Signup!')"
