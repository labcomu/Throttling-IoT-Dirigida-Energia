import pandas as pd
from scipy.stats import spearmanr

df = pd.read_csv('resultadosObtidos.csv')

devices = ['DISP1', 'DISP2', 'DISP3', 'DISP4']
ivars = [
    'request_interval',
    'harvest_value',
    'buffer_size',
    'node_idle_cost',
    'node_active_cost',
    'transmission_cost',
]

header = "{:<22} {:<4}  {:>7}  {:>7}  {:>7}  {:>7}".format(
    'Variavel', 'Met', 'DISP1', 'DISP2', 'DISP3', 'DISP4')
print(header)
print('-' * 60)

for var in ivars:
    for metric, mname in [('allowed_rate', 'TA'), ('response_rate', 'TR')]:
        vals = []
        for d in devices:
            sub = df[df['node'] == d]
            rs, _ = spearmanr(sub[var], sub[metric])
            vals.append(rs)
        row = "{:<22} {:<4}  {:>+7.3f}  {:>+7.3f}  {:>+7.3f}  {:>+7.3f}".format(
            var, mname, *vals)
        print(row)
    print()
