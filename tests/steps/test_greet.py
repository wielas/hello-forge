"""BDD steps for the greeting chunk."""

from pytest_bdd import given, scenarios, then, when

from hello_forge.greet import greet

scenarios("../features/chunk_hello_1.feature")


@given("the package is installed", target_fixture="greet_fn")
def installed_package():
    return greet


@when('I greet "Forge"', target_fixture="result")
def greet_forge(greet_fn):
    return greet_fn("Forge")


@then('I get "Hello, Forge!"')
def greeting_is_correct(result):
    assert result == "Hello, Forge!"
