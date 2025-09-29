import math 

print("Probability of exactly 3 cars passing =",
      (math.exp(-5) * (5 ** 3)) / math.factorial(3))

print("Probablity of exactly 0 cars passing",
      (math.exp(-5) * (5 ** 0)) / math.factorial(0))

print("Probablity of 2 to 4 cars passing =",
      (math.exp(-5) * (5 ** 2)) / math.factorial(2) +
      (math.exp(-5) * (5 ** 3)) / math.factorial(3) +
      (math.exp(-5) * (5 ** 4)) / math.factorial(4))