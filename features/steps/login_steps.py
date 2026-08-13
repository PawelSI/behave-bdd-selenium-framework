from behave import given, when, then
from pages.login_page import LoginPage

@given('I open the SauceDemo login page')
def step_impl(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()

@when('I enter username "{user}" and password "{password}"')
def step_impl(context, user, password):
    context.login_page.login(user, password)

@when('I click the login button')
def step_impl(context):
    # Metoda login() w naszym POM już klika, ale tutaj możemy to rozbić
    # dla demonstracji BDD
    pass

@then('I should be redirected to the products page')
def step_impl(context):
    expected_url = "https://www.saucedemo.com/inventory.html"
    assert context.driver.current_url == expected_url
