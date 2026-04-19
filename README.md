# Mapping PubChem Molecules to Analysis-Ready Tables

A starter repo for pulling molecular properties into a tidy DataFrame.

## Project Structure
- `src/pubchem_mapper.py` fetch molecular properties for selected CIDs.
- `requirements.txt` includes `requests` and `pandas`.

## Run Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/pubchem_mapper.py
```

## References
- PubChem PUG REST: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- ChEMBL API docs: https://www.ebi.ac.uk/chembl/api/data/docs
- requests docs: https://requests.readthedocs.io/

## Next learning path
Live Courses: https://www.pharmaleap.in/live-classes
