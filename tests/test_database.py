from data_handling.database import store_data

def test_database():
    assert store_data() == "Data Stored Successfully"