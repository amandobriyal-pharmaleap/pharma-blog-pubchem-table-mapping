import requests
import pandas as pd


def fetch_pubchem(cids: list[int]) -> pd.DataFrame:
    rows = []
    for cid in cids:
        url = (
            "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/"
            f"{cid}/property/MolecularWeight,CanonicalSMILES/JSON"
        )
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        props = r.json().get("PropertyTable", {}).get("Properties", [])
        rows.extend(props)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = fetch_pubchem([2244, 1983])
    print(df)
