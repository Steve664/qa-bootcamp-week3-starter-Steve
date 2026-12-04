## Testing

### Running the Tests

Run the full test suite from the project root:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/test_capstone_api.py -v
pytest tests/test_capstone_database.py -v
pytest tests/test_agent.py -v
```

To display reasons for expected failures (`xfail`) and unexpected passes (`xpass`) in the summary, run:

```bash
pytest -rx
```

### Strict=True on Known Defects

When a test marked with `@pytest.mark.xfail(strict=True, ...)` starts passing, pytest reports an `XPASS(strict)` failure instead of treating it as a normal pass. This is useful because it alerts QA that a known defect may have been fixed and needs to be verified before removing the expected-failure marker.

### Test Suite Overview

- **`tests/test_capstone_api.py`**: Tests Toolshop API cart operations, including adding products, missing quantities and invalid quantity validation.
- **`tests/test_capstone_database.py`**: Checks database integrity using read-only SQL queries, including customer references, valid order item quantities, non-negative product stock and orders containing items.
- **`tests/test_shop_data.py`**: Checks shop database rules, including valid customer references and unique customer emails.
- **`tests/test_agent.py`**: Tests AI support agent behaviour, including correct tool selection, tool arguments and the number of steps taken.
- **`tests/test_cart.py`**: Tests existing shopping cart API functionality.
- **`tests/test_api.py`**: Tests existing API functionality.
- **`tests/test_profile_validator.py`**: Tests profile validation rules.
- **`tests/test_pytest_basics.py` and `tests/test_setup.py`**: Check basic pytest functionality and test environment setup.

### Expected Failures (xfail) and Known Defects

The following seven tests are marked as expected failures using `@pytest.mark.xfail(strict=True)`.

**AI support agent defects (4 tests)**

- `test_correct_tools_called[case3]`: The agent selects an incorrect tool for the request.
- `test_correct_arguments_used[case2]`: The agent supplies incorrect or additional tool arguments.
- `test_correct_arguments_used[case3]`: The agent supplies incorrect or additional tool arguments.
- `test_agent_uses_no_extra_steps[case3]`: The agent performs more steps than allowed.

**Database defects (3 tests)**

- `test_capstone_orders_reference_existing_customers`: Orders 1, 24 and 48 reference customers that do not exist.
- `test_capstone_order_items_have_valid_quantities`: Four order items contain zero or negative quantities.
- `test_capstone_every_order_has_at-least-one-item`: Orders 11 and 36 have no associated order items.

These failures are expected because they identify existing defects in the system. Strict expected-failure markers ensure that if a test starts passing unexpectedly, pytest reports an XPASS failure so the defect can be investigated.
