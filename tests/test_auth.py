from authentication.auth import login

def test_auth():
    assert login("citizen", "1234") == True