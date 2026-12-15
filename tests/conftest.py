from unittest.mock import patch

import pytest


@pytest.fixture(autouse=True)
def nest_proxy_site():
    """Stops the Nest proxy from opening a real listening socket, which fails the test."""
    with patch('custom_components.wibeee.nest.web.TCPSite', autospec=True) as site:
        yield site
