from src.app import calculate_discount

def test_ten_percent_discount():
      # Expects 90.0, but buggy code returns -900.0
      assert calculate_discount(100, 10) == 90.0