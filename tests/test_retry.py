from boxrelay.retry import next_delay


def test_fourth_failure_waits_between_0_and_8_seconds():
    delay = next_delay(4)
    assert 0 <= delay <= 8


def test_cap():
    cap = next_delay(20)
    assert cap <= 300
