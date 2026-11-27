from  student_details import inr_to_usd

def test_inr_to_usd():
    assert inr_to_usd(9800) == 100

def test_inr_to_usd1():
    assert inr_to_usd(4900) == 50

def test_inr_to_usd2():
    assert inr_to_usd(980) == 10
