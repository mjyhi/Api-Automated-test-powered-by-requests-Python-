from api.audio_api import AudioAPI
from core.assertor import assert_status


def test_summary_missing_text(client):
    resp = client.post_json("/summary/generate", {})
    assert_status(resp, 422)


def test_chatgpt_missing_prompt(client):
    resp = client.post_json("/chatgpt/chat", {})
    assert_status(resp, 422)


def test_image_missing_prompt(client):
    resp = client.post_json("/image/generate", {})
    assert_status(resp, 422)


def test_audio_invalid_content_type(client):
    api = AudioAPI(client)
    resp = api.transcribe(("test.txt", b"hello", "text/plain"))
    assert_status(resp, 415)


def test_ai_text_tools_missing_query(client):
    resp = client.get("/ai/text-tools")
    assert_status(resp, 422)


def test_ai_image_gen_missing_prompt(client):
    resp = client.get("/ai/image-gen")
    assert_status(resp, 422)


def test_research_missing_query(client):
    resp = client.get("/research/search")
    assert_status(resp, 422)
