import copy

import pytest
import src.app as app_module
from fastapi.testclient import TestClient

ORIGINAL_ACTIVITIES = copy.deepcopy(app_module.activities)

@pytest.fixture(autouse=True)
def reset_activities():
    app_module.activities = copy.deepcopy(ORIGINAL_ACTIVITIES)
    yield
    app_module.activities = copy.deepcopy(ORIGINAL_ACTIVITIES)

@pytest.fixture
def client():
    return TestClient(app_module.app)
