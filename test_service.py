import pytest
from service import UserService, APIClient 

"""Testing the UserService function without relying on the API call (functionality only)"""
def test_get_username_with_mock(mocker):
    mock_api_client = mocker.Mock(spec=APIClient) # creating a mock API client
    
    # Mock get_user_data to return a fake user
    mock_api_client.get_user_data.return_value = {"id": 1, "name": "Alice"}
    
    service = UserService(mock_api_client) # injecting the mock api client
    
    result = service.get_username(1) # calling the method that depends on the mock
    
    # Assertions to ensure api was called
    assert result == "ALICE" # check if processing was don correctly
    mock_api_client.get_user_data.assert_called_once_with(1) # ensure the correct api call is checked
    