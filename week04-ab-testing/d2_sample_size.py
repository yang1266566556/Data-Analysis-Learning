"""D2: sample size calculation with statsmodels."""

from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize


baseline = 0.10
target = 0.12
alpha = 0.05
power = 0.80

effect_size = proportion_effectsize(target, baseline)
analysis = NormalIndPower()
sample_size = analysis.solve_power(effect_size=effect_size, power=power, alpha=alpha, ratio=1)

print(round(sample_size))
