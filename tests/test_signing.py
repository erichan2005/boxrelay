from boxrelay import signing

SECRET = b"professor-oak"
BODY = b"Pikachu moved from Box 1 to Box 2"
SENT_AT = 1000


def test_real_message_is_accepted():
    signature = signing.sign(SECRET, SENT_AT, BODY)
    assert signing.verify(SECRET, SENT_AT, BODY, signature, now=1010) is True


def test_altered_message_is_rejected():
    signature = signing.sign(SECRET, SENT_AT, BODY)
    altered = b"Mewtwo moved from Box 1 to Box 2"
    assert signing.verify(SECRET, SENT_AT, altered, signature, now=1010) is False


def test_old_message_is_rejected():
    signature = signing.sign(SECRET, SENT_AT, BODY)
    assert signing.verify(SECRET, SENT_AT, BODY, signature, now=1301) is False


def test_changed_timestamp_is_rejected():
    signature = signing.sign(SECRET, SENT_AT, BODY)
    assert signing.verify(SECRET, 1300, BODY, signature, now=1301) is False
