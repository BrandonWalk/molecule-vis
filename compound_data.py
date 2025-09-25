from typing import Union
import pubchempy as pcp


def get_compound_data(identifier: Union[str, int], namespace: str):
    compound = pcp.get_compounds(identifier, namespace)[0]
    compound = pcp.Compound.from_cid(compound.cid, record_type="3d")  # Aspirin
    compound_dictionary = compound.to_dict(properties=["atoms", "bonds"])
    return compound_dictionary


def get_cords_from_aid(aid: int, compound_dictionary: dict):
    for atom in compound_dictionary["atoms"]:
        if atom["aid"] == aid:
            return atom
