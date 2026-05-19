def calculate_discount(price, pct):
      # Bug: pct is treated as a fraction, not a percentage
      return price - (price * pct)