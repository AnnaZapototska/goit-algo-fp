import random
from collections import Counter
import matplotlib.pyplot as plt

# Number of simulations
num_rolls = 100000

# List to store sums
sums = []

# Simulation of rolling two dice
for _ in range(num_rolls):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    total = dice1 + dice2
    sums.append(total)

# Count occurrences of each sum
counts = Counter(sums)

# Analytical probabilities
analytical_probabilities = {
    total: (6 - abs(7 - total)) / 36
    for total in range(2, 13)
}

# Print results table
print(f"{'Sum':^6} | {'Monte Carlo':^15} | {'Analytical':^15}")
print("-" * 43)

monte_carlo_probs = []

for total in range(2, 13):
    probability = counts[total] / num_rolls
    monte_carlo_probs.append(probability)

    print(
        f"{total:^6} | "
        f"{probability * 100:>10.2f}% | "
        f"{analytical_probabilities[total] * 100:>10.2f}%"
    )

# Plot graph
totals = list(range(2, 13))
analytical_values = [analytical_probabilities[t] for t in totals]

plt.figure(figsize=(10, 6))

plt.plot(
    totals,
    monte_carlo_probs,
    marker='o',
    label='Monte Carlo'
)

plt.plot(
    totals,
    analytical_values,
    marker='s',
    linestyle='--',
    label='Analytical'
)

plt.title("Probabilities of sums when rolling two dice")
plt.xlabel("Sum")
plt.ylabel("Probability")
plt.xticks(totals)
plt.grid(True)
plt.legend()

plt.show()