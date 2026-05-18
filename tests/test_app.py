import src.app as app_module


def test_get_activities_returns_activity_list(client):
    # Arrange
    expected_activity = "Chess Club"

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    response_data = response.json()
    assert expected_activity in response_data
    assert response_data[expected_activity]["description"] == "Learn strategies and compete in chess tournaments"
    assert isinstance(response_data[expected_activity]["participants"], list)


def test_signup_for_activity_adds_participant(client):
    # Arrange
    email = "teststudent@mergington.edu"
    activity_name = "Chess Club"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity_name}"}
    assert email in app_module.activities[activity_name]["participants"]


def test_signup_for_invalid_activity_returns_404(client):
    # Arrange
    invalid_activity_name = "Nonexistent Club"
    email = "ghost@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{invalid_activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_duplicate_signup_returns_400(client):
    # Arrange
    activity_name = "Chess Club"
    existing_email = "daniel@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": existing_email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already registered for this activity"
