from pkg.calculator import Calculator

calc = Calculator()

# The reported bug: 3 + 7 * 2 should be 17, not 20
result = calc.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")
assert result == 17, f"Expected 17, got {result}"

# Additional sanity checks
assert calc.evaluate("2 * 3 + 4") == 10
assert calc.evaluate("10 - 2 - 3") == 5
assert calc.evaluate("8 / 2 * 2") == 8
assert calc.evaluate("3 + 5") == 8
print("All tests passed!")