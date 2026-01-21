from rdkit import Chem
class Molecule_tester():
    def __init__(self, molecule_set):
        self.molecule_set = molecule_set
    def run(self):
        self.test_valence = set()
        self.test_degree = set()
        self.test_Hnum = set()
        self.test_hybrid = set()
        self.test_charge = set()
        self.test_atom = set()
        for i in self.molecule_set:
            mol = Chem.MolFromSmiles(i)
            for atom in mol.GetAtoms():
                self.test_valence.add(atom.GetTotalValence())
                self.test_degree.add(atom.GetDegree())
                self.test_Hnum.add(atom.GetTotalNumHs())
                self.test_hybrid.add(atom.GetHybridization())
                self.test_charge.add(atom.GetFormalCharge())
                self.test_atom.add(atom.GetAtomicNum())
        self.test_type = set()
        self.test_aroma = set()
        self.test_ring = set()
        for i in self.molecule_set:
            mol = Chem.MolFromSmiles(i)
            for bond in mol.GetBonds():
                self.test_type.add(bond.GetBondType().name.lower())
                self.test_aroma.add(bond.GetIsAromatic()&1)
                self.test_ring.add(bond.IsInRing()&1)

        report = [self.test_valence, self.test_degree, self.test_Hnum,
                    self.test_hybrid, self.test_charge, self.test_atom,
                    self.test_type, self.test_aroma, self.test_ring]
        return report