"""Tests Météo-France module. PictureOfTheDay class."""

from unittest.mock import Mock

from meteofrance_api import MeteoFranceClient
from meteofrance_api import const


def test_picture_of_the_day() -> None:
    """Test weather picture of the day results from API."""
    client = MeteoFranceClient()

    potd = client.get_picture_of_the_day()

    assert potd.description
    params = "?domain=france&report_type=observation&report_subtype=image%20du%20jour&format=jpg"  # noqa: B950
    token_param = f"&token={const.METEOFRANCE_API_TOKEN}"
    path = "/v2/report"
    assert_url = f"{const.METEOFRANCE_API_URL}{path}{params}{token_param}"
    assert potd.image_url == assert_url


def test_picture_of_the_day_custom_token(requests_mock: Mock) -> None:
    """Test picture of the day image URL uses custom access token."""
    client = MeteoFranceClient(access_token="custom_token")
    requests_mock.request(
        "get",
        f"{const.METEOFRANCE_API_URL}/v2/report",
        text="Picture description",
    )

    potd = client.get_picture_of_the_day()

    assert potd.description == "Picture description"
    params = "?domain=france&report_type=observation&report_subtype=image%20du%20jour&format=jpg"
    assert (
        potd.image_url
        == f"{const.METEOFRANCE_API_URL}/v2/report{params}&token=custom_token"
    )
