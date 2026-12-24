import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Fit and apply per-feature min-max scaling with constant-column handling.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
