# Mapping PubChem Molecules to Analysis-Ready Tables

Small data hygiene steps make downstream analysis much more reliable.

```python
import requests
import pandas as pd

cids = [2244, 1983]
rows = []
for cid in cids:
    u = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/MolecularWeight,CanonicalSMILES/JSON"
    r = requests.get(u, timeout=30)
    r.raise_for_status()
    rows.extend(r.json()["PropertyTable"]["Properties"])

print(pd.DataFrame(rows))
```

## References
- PubChem PUG REST: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- ChEMBL API: https://www.ebi.ac.uk/chembl/api/data/docs
- requests docs: https://requests.readthedocs.io/

## Next learning path
A practical route for building these workflows end-to-end is in Live Courses: https://www.pharmaleap.in/live-classes
