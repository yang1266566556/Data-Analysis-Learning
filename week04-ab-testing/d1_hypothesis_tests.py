"""D1: compare two conversion rates and print a confidence interval."""

from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep


successes = [120, 135]
samples = [1000, 1000]
stat, p_value = proportions_ztest(successes, samples)
low, high = confint_proportions_2indep(successes[0], samples[0], successes[1], samples[1])

print({"z_stat": round(stat, 3), "p_value": round(p_value, 4), "diff_ci": (round(low, 4), round(high, 4))})
