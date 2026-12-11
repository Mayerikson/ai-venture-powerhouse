from avc.security import contains_secret_material

def test_github_token_like_value_is_detected():
    assert contains_secret_material("token=ghp_" + "A" * 30)

def test_benign_text_is_not_detected():
    assert not contains_secret_material("Planejar status do projeto ICS")
