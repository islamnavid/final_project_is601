
"""
Module 14: Playwright End-to-End Tests for BREAD Functionality.

Tests successful calculation operations, invalid inputs,
authentication requirements, ownership restrictions,
and backend error handling.
"""

from uuid import uuid4

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture
def base_url(fastapi_server):
    return fastapi_server.rstrip("/")


def register_user(page: Page, base_url: str):
    unique_id = uuid4().hex[:10]

    user = {
        "username": f"tester_{unique_id}",
        "email": f"tester_{unique_id}@example.com",
        "first_name": "Test",
        "last_name": "User",
        "password": "TestPass123!",
        "confirm_password": "TestPass123!"
    }

    response = page.request.post(
        f"{base_url}/auth/register",
        data=user
    )

    assert response.status == 201, response.text()

    response = page.request.post(
        f"{base_url}/auth/login",
        data={
            "username": user["username"],
            "password": user["password"]
        }
    )

    assert response.status == 200, response.text()

    return response.json()["access_token"]


@pytest.fixture
def authenticated_page(page: Page, base_url: str):
    token = register_user(page, base_url)

    page.goto(f"{base_url}/login")

    page.evaluate(
        "(token) => localStorage.setItem('access_token', token)",
        token
    )

    page.goto(f"{base_url}/dashboard")

    expect(page.locator("#calculationForm")).to_be_visible()

    return page, token


def auth_headers(token):
    return {
        "Authorization": f"Bearer {token}"
    }


def create_calculation(page, base_url, token, operation, inputs):
    response = page.request.post(
        f"{base_url}/calculations",
        headers=auth_headers(token),
        data={
            "type": operation,
            "inputs": inputs
        }
    )

    assert response.status == 201, response.text()

    return response.json()


# ---------------------------------------------------------
# POSITIVE TESTS
# ---------------------------------------------------------

def test_bread_complete_workflow(authenticated_page, base_url):
    page, token = authenticated_page

    # ADD
    page.locator("#calcType").select_option("addition")
    page.locator("#calcInputs").fill("10, 20, 30")

    with page.expect_response(
        lambda response:
        response.url.endswith("/calculations")
        and response.request.method == "POST"
    ) as response_info:
        page.locator(
            "#calculationForm button[type='submit']"
        ).click()

    response = response_info.value

    assert response.status == 201

    calculation = response.json()
    calculation_id = calculation["id"]

    assert calculation["result"] == 60

    # BROWSE
    row = page.locator("#calculationsTable tr").filter(
        has=page.locator(
            f"a[href='/dashboard/view/{calculation_id}']"
        )
    )

    expect(row).to_be_visible()
    expect(row).to_contain_text("60")

    # READ
    row.locator(
        f"a[href='/dashboard/view/{calculation_id}']"
    ).click()

    expect(page).to_have_url(
        f"{base_url}/dashboard/view/{calculation_id}"
    )

    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(token)
    )

    assert response.status == 200
    assert response.json()["result"] == 60

    # EDIT
    page.goto(
        f"{base_url}/dashboard/edit/{calculation_id}"
    )

    expect(page.locator("#calcInputs")).to_be_visible()

    page.locator("#calcInputs").fill("20, 30, 40")

    with page.expect_response(
        lambda response:
        response.url.endswith(
            f"/calculations/{calculation_id}"
        )
        and response.request.method == "PUT"
    ) as response_info:
        page.locator(
            "#editCalculationForm button[type='submit']"
        ).click()

    response = response_info.value

    assert response.status == 200
    assert response.json()["result"] == 90
    assert response.json()["inputs"] == [20, 30, 40]

    expect(page).to_have_url(
        f"{base_url}/dashboard/view/{calculation_id}"
    )

    # DELETE
    page.goto(f"{base_url}/dashboard")

    delete_button = page.locator(
        f".delete-calc[data-id='{calculation_id}']"
    )

    expect(delete_button).to_be_visible()

    page.once("dialog", lambda dialog: dialog.accept())

    with page.expect_response(
        lambda response:
        response.url.endswith(
            f"/calculations/{calculation_id}"
        )
        and response.request.method == "DELETE"
    ) as response_info:
        delete_button.click()

    assert response_info.value.status == 204

    expect(delete_button).to_have_count(0)

    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(token)
    )

    assert response.status == 404


@pytest.mark.parametrize(
    "operation, inputs, expected_result",
    [
        ("addition", [10, 20], 30),
        ("subtraction", [50, 20], 30),
        ("multiplication", [5, 6], 30),
        ("division", [90, 3], 30),
    ]
)
def test_all_calculation_operations(
    authenticated_page,
    base_url,
    operation,
    inputs,
    expected_result
):
    page, token = authenticated_page

    page.locator("#calcType").select_option(operation)

    page.locator("#calcInputs").fill(
        ", ".join(str(value) for value in inputs)
    )

    with page.expect_response(
        lambda response:
        response.url.endswith("/calculations")
        and response.request.method == "POST"
    ) as response_info:
        page.locator(
            "#calculationForm button[type='submit']"
        ).click()

    response = response_info.value

    assert response.status == 201
    assert response.json()["result"] == expected_result


# ---------------------------------------------------------
# NEGATIVE FRONTEND TESTS
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_inputs",
    [
        "10",
        "10, abc, 20",
        "10abc, 20",
        "10,,20",
    ]
)
def test_invalid_calculation_inputs(
    authenticated_page,
    base_url,
    invalid_inputs
):
    page, token = authenticated_page

    page.locator("#calcType").select_option("addition")
    page.locator("#calcInputs").fill(invalid_inputs)

    page.locator(
        "#calculationForm button[type='submit']"
    ).click()

    expect(page.locator("#errorAlert")).to_be_visible()

    response = page.request.get(
        f"{base_url}/calculations",
        headers=auth_headers(token)
    )

    assert response.status == 200
    assert response.json() == []


def test_frontend_division_by_zero(
    authenticated_page,
    base_url
):
    page, token = authenticated_page

    page.locator("#calcType").select_option("division")
    page.locator("#calcInputs").fill("100, 0")

    page.locator(
        "#calculationForm button[type='submit']"
    ).click()

    expect(page.locator("#errorAlert")).to_be_visible()

    response = page.request.get(
        f"{base_url}/calculations",
        headers=auth_headers(token)
    )

    assert response.status == 200
    assert response.json() == []


def test_invalid_edit_inputs(
    authenticated_page,
    base_url
):
    page, token = authenticated_page

    calculation = create_calculation(
        page, base_url, token, "addition", [10, 20]
    )

    calculation_id = calculation["id"]

    page.goto(
        f"{base_url}/dashboard/edit/{calculation_id}"
    )

    expect(page.locator("#calcInputs")).to_be_visible()

    page.locator("#calcInputs").fill("10, abc, 20")

    page.locator(
        "#editCalculationForm button[type='submit']"
    ).click()

    expect(page.locator("#errorAlert")).to_be_visible()

    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(token)
    )

    assert response.status == 200
    assert response.json()["inputs"] == [10, 20]
    assert response.json()["result"] == 30


# ---------------------------------------------------------
# NEGATIVE BACKEND TESTS
# ---------------------------------------------------------

def test_backend_division_by_zero_rollback(
    authenticated_page,
    base_url
):
    page, token = authenticated_page

    calculation = create_calculation(
        page, base_url, token, "division", [100, 5]
    )

    calculation_id = calculation["id"]

    response = page.request.put(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(token),
        data={"inputs": [100, 0]}
    )

    assert response.status == 400
    assert "divide by zero" in response.json()["detail"].lower()

    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(token)
    )

    assert response.status == 200

    saved_calculation = response.json()

    assert saved_calculation["inputs"] == [100, 5]
    assert saved_calculation["result"] == 20
    assert saved_calculation["updated_at"] == calculation["updated_at"]


@pytest.mark.parametrize(
    "payload",
    [
        {"type": "addition", "inputs": [10]},
        {"type": "addition", "inputs": [10, "abc"]},
        {"type": "invalid", "inputs": [10, 20]},
        {"type": "division", "inputs": [100, 0]},
    ]
)
def test_invalid_api_payload(
    authenticated_page,
    base_url,
    payload
):
    page, token = authenticated_page

    response = page.request.post(
        f"{base_url}/calculations",
        headers=auth_headers(token),
        data=payload
    )

    assert response.status == 422


def test_calculation_not_found(
    authenticated_page,
    base_url
):
    page, token = authenticated_page

    response = page.request.get(
        f"{base_url}/calculations/{uuid4()}",
        headers=auth_headers(token)
    )

    assert response.status == 404


def test_invalid_calculation_id(
    authenticated_page,
    base_url
):
    page, token = authenticated_page

    response = page.request.get(
        f"{base_url}/calculations/invalid-id",
        headers=auth_headers(token)
    )

    assert response.status == 400


# ---------------------------------------------------------
# AUTHENTICATION AND AUTHORIZATION TESTS
# ---------------------------------------------------------

def test_unauthenticated_dashboard(page: Page, base_url):
    page.goto(f"{base_url}/dashboard")

    expect(page).to_have_url(f"{base_url}/login")


def test_unauthorized_api_requests(page: Page, base_url):
    calculation_url = f"{base_url}/calculations/{uuid4()}"

    responses = [
        page.request.get(
            f"{base_url}/calculations"
        ),
        page.request.post(
            f"{base_url}/calculations",
            data={
                "type": "addition",
                "inputs": [10, 20]
            }
        ),
        page.request.get(calculation_url),
        page.request.put(
            calculation_url,
            data={"inputs": [20, 30]}
        ),
        page.request.delete(calculation_url),
    ]

    for response in responses:
        assert response.status == 401


def test_calculation_ownership(
    authenticated_page,
    base_url
):
    page, owner_token = authenticated_page

    calculation = create_calculation(
        page,
        base_url,
        owner_token,
        "multiplication",
        [5, 6]
    )

    calculation_id = calculation["id"]

    other_token = register_user(page, base_url)

    # Another user cannot browse the owner's calculations.
    response = page.request.get(
        f"{base_url}/calculations",
        headers=auth_headers(other_token)
    )

    assert response.status == 200
    assert response.json() == []

    # Another user cannot read the calculation.
    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(other_token)
    )

    assert response.status == 404

    # Another user cannot edit the calculation.
    response = page.request.put(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(other_token),
        data={"inputs": [100, 200]}
    )

    assert response.status == 404

    # Another user cannot delete the calculation.
    response = page.request.delete(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(other_token)
    )

    assert response.status == 404

    # Verify the owner's calculation remains unchanged.
    response = page.request.get(
        f"{base_url}/calculations/{calculation_id}",
        headers=auth_headers(owner_token)
    )

    assert response.status == 200
    assert response.json()["result"] == 30


@pytest.mark.parametrize("operation,inputs,expected", [
    ("exponentiation", "2, 3", 8),
    ("exponentiation", "2, -2", 0.25),
    ("modulus", "10, 3", 1),
    ("modulus", "-10, 3", 2),
])
def test_advanced_operations_ui(
    authenticated_page, base_url, operation, inputs, expected
):
    page, token = authenticated_page

    page.locator("#calcType").select_option(operation)
    page.locator("#calcInputs").fill(inputs)

    with page.expect_response(
        lambda response:
        response.url.endswith("/calculations")
        and response.request.method == "POST"
    ) as response_info:
        page.locator(
            "#calculationForm button[type='submit']"
        ).click()

    response = response_info.value
    assert response.status == 201, response.text()

    calculation = response.json()
    assert calculation["result"] == pytest.approx(expected)

    saved = page.request.get(
        f"{base_url}/calculations/{calculation['id']}",
        headers=auth_headers(token)
    )

    assert saved.status == 200
    assert saved.json()["result"] == pytest.approx(expected)


@pytest.mark.parametrize("operation,inputs", [
    ("modulus", "10, 0"),
    ("modulus", "10, 3, 2"),
    ("exponentiation", "-2, 0.5"),
    ("exponentiation", "10, 1000"),
])
def test_invalid_advanced_operations_ui(
    authenticated_page, base_url, operation, inputs
):
    page, token = authenticated_page

    page.locator("#calcType").select_option(operation)
    page.locator("#calcInputs").fill(inputs)

    page.locator(
        "#calculationForm button[type='submit']"
    ).click()

    expect(page.locator("#errorAlert")).to_be_visible()

    response = page.request.get(
        f"{base_url}/calculations",
        headers=auth_headers(token)
    )

    assert response.status == 200
    assert response.json() == []
