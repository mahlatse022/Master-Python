import math  # Import the math module to use mathematical functions

variable = 2.7  # Assigning the value 2.7 to the variable named 'variable'

# Basic mathematical functions
print(round(variable))  # Rounds the number to the nearest integer (returns 3)
print(abs(-28))  # Returns the absolute value of -28 (returns 28)
print(math.ceil(variable))  # Returns the smallest integer greater than or equal to 2.7 (returns 3)
print(math.floor(variable))  # Returns the largest integer less than or equal to 2.7 (returns 2)
print(math.trunc(variable))  # Truncates the decimal part and returns only the integer part (returns 2)
print(math.isqrt(6))  # Returns the integer square root of 6 (returns 2)

# Use a valid value for asin
valid_value = 0.5  # asin() domain is [-1, 1]
print(math.asin(valid_value))  # Returns the arc sine (inverse sine) of 0.5 (returns ~0.5236 radians)

# Constants
print(math.pi)  # Returns the mathematical constant π (approximately 3.141592653589793)
print(math.e)  # Returns Euler’s number e (approximately 2.718281828459045)

# Power and roots
print(math.pow(2, 3))  # Returns 2 raised to the power of 3 (returns 8.0)
print(math.sqrt(25))  # Returns the square root of 25 (returns 5.0)

# Logarithmic functions
print(math.log(10))  # Returns the natural logarithm (base e) of 10
print(math.log10(100))  # Returns the base-10 logarithm of 100 (returns 2.0)
print(math.log2(8))  # Returns the base-2 logarithm of 8 (returns 3.0)

# Trigonometric functions
print(math.sin(math.pi / 2))  # Returns the sine of 90° (π/2 radians) — result is 1.0
print(math.cos(math.pi))  # Returns the cosine of 180° (π radians) — result is -1.0
print(math.tan(math.pi / 4))  # Returns the tangent of 45° (π/4 radians) — result is 1.0

# Inverse trigonometric functions
print(math.asin(1))  # Returns the arc sine (inverse sine) of 1 (returns π/2)
print(math.acos(-1))  # Returns the arc cosine (inverse cosine) of -1 (returns π)
print(math.atan(1))  # Returns the arc tangent (inverse tangent) of 1 (returns π/4)

# Degree-radian conversion
print(math.degrees(math.pi))  # Converts radians to degrees (returns 180.0)
print(math.radians(180))  # Converts degrees to radians (returns 3.141592653589793)

# Exponential functions
print(math.exp(2))  # Returns e raised to the power of 2 (returns 7.38905609893065)
print(math.expm1(2))  # Returns e^x - 1 (more accurate for small x values)

# Factorial and combinations
print(math.factorial(5))  # Returns the factorial of 5 (5! = 120)
print(math.comb(5, 2))  # Returns the number of combinations (5 choose 2) — returns 10
print(math.perm(5, 2))  # Returns the number of permutations (5P2) — returns 20

# Greatest common divisor
print(math.gcd(12, 18))  # Returns the greatest common divisor (returns 6)

# Define custom LCM for compatibility
def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

print(lcm(12, 18))  # Returns the least common multiple (returns 36)

# Hypotenuse and distance
print(math.hypot(3, 4))  # Returns the Euclidean norm √(3² + 4²) = 5.0
print(math.dist((1, 2), (4, 6)))  # Returns the Euclidean distance between two points (returns 5.0)

# Floating-point checks
print(math.isfinite(10))  # Returns True if the number is neither infinite nor NaN
print(math.isnan(float('nan')))  # Returns True if the value is NaN (Not a Number)
print(math.isinf(float('inf')))  # Returns True if the value is infinity
