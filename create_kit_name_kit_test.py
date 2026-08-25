import data
import sender_stand_request


def get_kit_body(name):
    current_kit_body = data.kit_body.copy()
    current_kit_body["name"] = name
    return current_kit_body

def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)
    print("RESPONSE:", response.json())

    return response.json()["authToken"]

def positive_assert(kit_body):
    auth_token = get_new_user_token()

    response = sender_stand_request.post_new_client_kit(
        kit_body,
        auth_token
    )
    assert response.status_code == 201

def negative_assert_code_400(kit_body):
        auth_token = get_new_user_token()

        response = sender_stand_request.post_new_client_kit(
            kit_body,
            auth_token
        )

        assert response.status_code == 400

def test_create_kit_name_one_character():
            kit_body = get_kit_body("A")
            positive_assert(kit_body)

def test_create_kit_name_511_characters():
            kit_body = get_kit_body("A" * 511)
            positive_assert(kit_body)

def test_create_kit_name_empty():
            kit_body = get_kit_body("")
            negative_assert_code_400(kit_body)

def test_create_kit_name_512_characters():
            kit_body = get_kit_body("A" * 512)
            negative_assert_code_400(kit_body)

def test_create_kit_name_special_characters():
            kit_body = get_kit_body("\"№%@\",")
            positive_assert(kit_body)

def test_create_kit_name_spaces():
            kit_body = get_kit_body(" A Aaa ")
            positive_assert(kit_body)

def test_create_kit_name_numbers():
            kit_body = get_kit_body("123")
            positive_assert(kit_body)

def test_create_kit_without_name():
            kit_body = {}
            negative_assert_code_400(kit_body)

def test_create_kit_name_number():
            kit_body = {
                "name": 123
            }
            negative_assert_code_400(kit_body)