from urllib.parse import quote


def test_unregister_removes_participant_successfully(client):
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.delete(endpoint)
    result = response.json()
    activities_response = client.get("/activities")
    participants = activities_response.json()[activity_name]["participants"]

    # Assert
    assert response.status_code == 200
    assert result["message"] == f"Unregistered {email} from {activity_name}"
    assert email not in participants


def test_unregister_returns_404_for_unknown_activity(client):
    # Arrange
    activity_name = "Unknown Club"
    email = "student@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.delete(endpoint)
    result = response.json()

    # Assert
    assert response.status_code == 404
    assert result["detail"] == "Activity not found"


def test_unregister_returns_404_when_participant_not_signed_up(client):
    # Arrange
    activity_name = "Chess Club"
    email = "not.registered@mergington.edu"
    endpoint = f"/activities/{quote(activity_name)}/signup?email={quote(email)}"

    # Act
    response = client.delete(endpoint)
    result = response.json()

    # Assert
    assert response.status_code == 404
    assert result["detail"] == "Student is not signed up for this activity"


def test_unregister_returns_422_when_email_is_missing(client):
    # Arrange
    activity_name = "Chess Club"
    endpoint = f"/activities/{quote(activity_name)}/signup"

    # Act
    response = client.delete(endpoint)

    # Assert
    assert response.status_code == 422
