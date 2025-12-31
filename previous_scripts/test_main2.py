import pytest
from main2 import UserManager

@pytest.fixture # you can run this fixture before each test to give you fresh "data" or "instance"
def user_manager():
    """Creates a fresh instance of UserManager before each test"""
    return UserManager()

# this global variable will make the test fail because the instance is not cleared with .fixture
# user_manager = UserManager() 

def test_add_user(user_manager):
    assert user_manager.add_user("john_doe", "john@example.com") == True
    assert user_manager.get_user("john_doe") == "john@example.com"
    
def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe", "john@example.com")
    with pytest.raises(ValueError):
        user_manager.add_user("john_doe", "another@example.com")
        
        
