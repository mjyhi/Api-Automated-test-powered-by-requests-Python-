from api.basic_api import BasicAPI
from core.assertor import assert_status, assert_json_value


def test_root_message(client, test_data):
    api = BasicAPI(client)
    resp = api.root()
    assert_status(resp, 200)
    assert_json_value(resp, "message", test_data["basic"]["root"]["message"])


def test_health_check(client, test_data):
    api = BasicAPI(client)
    resp = api.health()
    assert_status(resp, 200)
    assert_json_value(resp, "status", test_data["basic"]["health"]["status"])
