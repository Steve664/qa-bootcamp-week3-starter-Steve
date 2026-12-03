## Running the Tests

### Install dependencies

Activate your virtual environment and install the required packages:

```bash
pip install -r requirements.txt
```

### Run all tests

From the project root, run:

```bash
pytest -v
```

To run a specific test file:

```bash
pytest -v tests/test_cart.py
pytest -v tests/test_shop_data.py
```

### Test File Coverage

- **`tests/test_cart.py`** – Tests adding a product to a cart, checking the cart contents and quantity, and verifying that a missing quantity is rejected.
- **`tests/test_shop_data.py`** – Checks database data quality by verifying that every order belongs to an existing customer and that customer email addresses are unique.
- **`tests/conftest.py`** – Contains shared fixtures for creating and cleaning up test carts and opening the SQLite database in read-only mode.

The tests use pytest and make API requests to the Practice Software Testing API. The database tests read from `data/shop.db` without modifying its contents.

## Running Tests

Run the regression test suite in `tests/`:

```bash
pytest
```

Run today's experiments in `experiments/`:

```bash
pytest experiments/
```
