# tests/test_users.py

import pytest

# builder to reduce redundant code during tests
def user_payload(name="Paul", email="pl@atu.ie", age=25, sid="S1234567"):
    return {"name": name, "email": email, "age": age, "student_id": sid}

# tests user is successfully created in the database
def test_create_user(client):
    r = client.post("/api/users", json=user_payload())
    assert r.status_code == 201
