import pytest
from pages.home_page import HomePage

@pytest.fixture
def home(page):
    return HomePage(page)