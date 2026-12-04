import pytest

@pytest.fixture(scope= "function")
def preWork():
    print("This is pre setup")

@pytest.mark.smoke
def test_initialCheck(preWork):
    print("Pytest started")

def test_secondWork(preWork):
    print("This is second print")

@pytest.mark.skip
def test_thirdWork(preWork):
    print("This is third print")

@pytest.mark.smoke
def test_fourthWork(preWork):
    print("This is fourth print")
