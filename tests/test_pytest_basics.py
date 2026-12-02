from main import getWeather, add, divide

def test_getWeather():
    assert getWeather(30) == "hot!"
    assert getWeather(0) == "cold!"
    assert getWeather(15) == "moderate."

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(-6, 3) == -2
    assert divide(0, 1) == 0

    try:
        divide(10, 0)
    except ValueError as e:
        assert str(e) == "Cannot divide by zero."