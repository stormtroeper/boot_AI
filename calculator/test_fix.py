from pkg.calculator import Calculator

calc = Calculator()
result = calc.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")

# Test other precedence cases
result2 = calc.evaluate("10 - 3 * 2")
print(f"10 - 3 * 2 = {result2}")

result3 = calc.evaluate("2 + 3 * 4")
print(f"2 + 3 * 4 = {result3}")

result4 = calc.evaluate("3 * 4 + 5")
print(f"3 * 4 + 5 = {result4}")