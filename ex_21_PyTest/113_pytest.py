import pytest

@pytest.mark.reg
def test_ans1():
    assert 3==3

@pytest.mark.smoke
def test_ans2():
    assert 3=='3'
