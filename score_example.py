"""Grade the public demonstration answer with the v0.1 comparison rules."""
import argparse
import json
from decimal import Decimal
from pathlib import Path

def grade(tolerance,ref,raw):
    def pairs(z):
        t=dict(z)
        if len(t)!=len(z):raise ValueError
        return t
    try:obj=json.loads(raw,parse_float=Decimal,parse_int=Decimal,object_pairs_hook=pairs)
    except (ValueError,TypeError,RecursionError,ArithmeticError):obj={}
    if not isinstance(obj,dict):obj={}
    def same(a,b):
        if type(a)==list:return type(b)==list and len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
        if not isinstance(b,Decimal) or not b.is_finite():return False
        if type(a)==int:return b==a
        try:return abs(b-Decimal(str(a)))<=tolerance
        except ArithmeticError:return False
    flags={k:same(v,obj.get(k)) for k,v in ref.items()}
    return dict(status='scored',passed=all(flags.values()),checks=flags)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answer", type=Path)
    args = parser.parse_args()
    reference = Path(__file__).resolve().parent / "example/F-L3-reference.json"
    result = grade(Decimal("0.000001"), json.loads(reference.read_text(encoding="utf-8")),
                   args.answer.read_text(encoding="utf-8"))
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
