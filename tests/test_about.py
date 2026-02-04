from api.about_api import AboutAPI
from core.assertor import assert_status, assert_json_keys


def test_about_info(client, test_data):
    api = AboutAPI(client)
    resp = api.get_about()
    assert_status(resp, 200)
    assert_json_keys(resp, test_data["about"]["keys"])
