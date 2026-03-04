import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--base_url",
        default="https://jsonplaceholder.typicode.com/",
        help="base url"
    )


@pytest.fixture
def base_url(request):
    return request.config.getoption("--base_url")
