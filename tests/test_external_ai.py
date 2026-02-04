import os
import pytest

from api.ai_tools_api import AIToolsAPI
from api.audio_api import AudioAPI
from api.chatgpt_api import ChatGPTAPI
from api.image_api import ImageAPI
from api.research_api import ResearchAPI
from api.summary_api import SummaryAPI
from core.assertor import assert_status, assert_json_keys


@pytest.mark.external
def test_summary_generate_success(client):
    api = SummaryAPI(client)
    resp = api.generate("This is a long text that needs to be summarized.")
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["summary"])
    assert isinstance(data["summary"], str) and data["summary"].strip()


@pytest.mark.external
def test_chatgpt_chat_success(client):
    api = ChatGPTAPI(client)
    resp = api.chat("What is the capital of Australia?")
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["response"])
    assert isinstance(data["response"], str) and data["response"].strip()


@pytest.mark.external
def test_image_generate_success(client):
    api = ImageAPI(client)
    resp = api.generate("A watercolor illustration of a robot teaching children")
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["image_url"])
    assert isinstance(data["image_url"], str) and data["image_url"].startswith("http")


@pytest.mark.external
def test_audio_transcribe_success(client):
    audio_path = os.getenv("AUDIO_SAMPLE_PATH")
    if not audio_path or not os.path.exists(audio_path):
        pytest.skip("AUDIO_SAMPLE_PATH not set or file not found")

    api = AudioAPI(client)
    with open(audio_path, "rb") as f:
        resp = api.transcribe((os.path.basename(audio_path), f.read(), "audio/mpeg"))
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["transcription"])
    assert isinstance(data["transcription"], str)


@pytest.mark.external
def test_ai_text_tools_success(client):
    api = AIToolsAPI(client)
    resp = api.text_tools("Explain overfitting in machine learning")
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["response"])
    assert isinstance(data["response"], str)


@pytest.mark.external
def test_ai_image_gen_success(client):
    api = AIToolsAPI(client)
    resp = api.image_gen("A minimalist icon of a teacher")
    assert_status(resp, 200)
    data = resp.json()
    assert "error" not in data, f"image-gen error: {data}"


@pytest.mark.external
def test_research_search_success(client):
    api = ResearchAPI(client)
    resp = api.search("large language models education")
    assert_status(resp, 200)
    data = assert_json_keys(resp, ["results"])
    assert isinstance(data["results"], list)
