from urllib.parse import quote


def test_signup_adds_participant_successfully(client):
    # Arrange
    activity_name = "Programming Class"
    email = "new.student@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.post(endpoint)
    result = response.json()
    activities_response = client.get("/activities")
    participants = activities_response.json()[activity_name]["participants"]

    # Assert
    assert response.status_code == 200
    assert result["message"] == f"Signed up {email} for {activity_name}"
    assert email in participants


def test_signup_returns_404_for_unknown_activity(client):
    # Arrange
    activity_name = "Unknown Club"
    email = "student@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.post(endpoint)
    result = response.json()

    # Assert
    assert response.status_code == 404
    assert result["detail"] == "Activity not found"


def test_signup_returns_400_for_duplicate_participant(client):
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.post(endpoint)
    result = response.json()

    # Assert
    assert response.status_code == 400
    assert result["detail"] == "Student already signed up for this activity"


def test_signup_returns_422_when_email_is_missing(client):
    # Arrange
    activity_name = "Chess Club"
    endpoint = f"/activities/{quote(activity_name)}/signup"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 422
