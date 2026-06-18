from citizen_services.service import citizen_service

def test_service():
    assert citizen_service() == "Service Available"