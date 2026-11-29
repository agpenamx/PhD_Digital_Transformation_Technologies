"""JARVIS DNA methods: educational local synthetic examples; NOT forensic casework."""
from collections import Counter
import math

ALPHABET = set("ACGT")

def validate(seq):
    if not isinstance(seq, str) or not seq.strip():
        raise ValueError("Nonempty DNA string required")
    seq = seq.strip().upper()
    if len(seq) > 100000 or not set(seq).issubset(ALPHABET):
        raise ValueError("Synthetic demo accepts only A/C/G/T, maximum 100000 bp")
    return seq

def revcomp(seq):
    return validate(seq).translate(str.maketrans("ACGT", "TGCA"))[::-1]

def summarize(seq):
    seq = validate(seq)
    n = len(seq)
    counts = Counter(seq)
    ps = [counts[b]/n for b in "ACGT" if counts[b]]
    return {"length": n, "counts": {b: counts[b] for b in "ACGT"},
            "gc_fraction": (counts["G"] + counts["C"])/n,
            "entropy_bits_per_base": -sum(p*math.log2(p) for p in ps),
            "reverse_complement": revcomp(seq)}

def hwe(p):
    if not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p <= 1:
        raise ValueError("p must be a finite allele frequency in [0,1]")
    q = 1 - p
    return {"AA": p*p, "AB": 2*p*q, "BB": q*q}

def illustrative_lr(genotype, p):
    """Perfect observation + unrelated HW random alternative; not a validated casework LR."""
    if not 0 < p < 1:
        raise ValueError("p must be strictly between 0 and 1")
    genotype = genotype.upper()
    if genotype == "BA":
        genotype = "AB"
    if genotype not in ("AA", "AB", "BB"):
        raise ValueError("Genotype must be AA, AB or BB")
    return {"lr": 1/hwe(p)[genotype],
            "warning": "Synthetic teaching model only: no errors, kinship, mixtures, substructure or drop-out modeled"}
