import pytest
from app import app

@pytest.fixture
def client():
    """Provides a test client for the Flask app"""
    app.config["TESTING"] = True # Enable testing mode, allowing output from the actual api
    with app.test_client() as client:
        yield client # Provide the test client instance, anytime client is used, a new client instance is created for testing

def test_add_user(client):
    """Test adding a new user"""
    response = client.post('/users', json={"id": 1, "name": "Alice"})
    
    assert response.status_code == 201
    assert response.json == {"id": 1, "name": "Alice"}
    
def test_get_user(client):
    """Test retrieving a user"""
    # Add a user first
    client.post('/users', json={"id": 2, "name": "Bob"})
    
    # Then retrieve the user with a get request after sending post
    response = client.get('/users/2')
    
    assert response.status_code == 200
    assert response.json == {"id":2, "name": "Bob"}

def test_get_user_not_found(client):
    """Test retrieving a non-existent user"""
    # Then retrieve the user with a get request 
    response = client.get('/users/99')
    
    assert response.status_code == 404
    assert response.json == {"error": "User not found"}
    
def test_add_duplicate_user(client):
    """Test addingd a duplicate user"""
    # Add a user first
    client.post('/users', json={"id": 3, "name": "Charlie"})
    response = client.post('/users', json={"id": 3, "name": "Charlie"})
    
    assert response.status_code == 400 
    assert response.json == {"id":2, "name": "Bob"}
    