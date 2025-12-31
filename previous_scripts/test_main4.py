import pytest
from main4 import get_weather

# mocker works because we installed the pytest mocker 
def test_get_weather(mocker):
    # mocking the api request to test the function only
    mock_get = mocker.patch("main4.requests.get")
    
    # set return values
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"temperature": 25, "condition": "Sunny"}
    
    # calling the mock function
    result = get_weather("Dubai")
    
    # Assertions (making sure the api was actually called)
    assert result == {"temperature": 25, "condition": "Sunny"}
    mock_get.assert_called_once_with("https://api.weather.com/v1/Dubai")
    