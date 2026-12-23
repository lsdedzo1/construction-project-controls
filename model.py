"""Earned value analysis on a fictional construction project."""
import csv
from dataclasses import dataclass
import argparse
from pathlib import Path

@dataclass(frozen=True)
class Period:
    month: int
    pv: float
    ev: float
    ac: float

# Cumulative USD; fictional data for a $1M project.
BAC = 1_000_000
PERIODS = (
    Period(1,100000,95000,110000),
    Period(2,240000,210000,235000),
    Period(3,400000,365000,395000),
    Period(4,590000,540000,560000),
    Period(5,780000,725000,800000),
    Period(6,900000,850000,930000),
)

def analyze(periods, bac):
    if bac<=0: raise ValueError("BAC must be positive")
    out=[]
    last=(0,0,0,0)
    for p in periods:
        if p.month<=last[0] or any(a<b for a,b in zip((p.pv,p.ev,p.ac),last[1:])):
            raise ValueError("Periods and cumulative amounts must be nondecreasing")
        if max(p.pv,p.ev)>bac: raise ValueError("PV and EV cannot exceed BAC")
        cpi=p.ev/p.ac if p.ac else None
        spi=p.ev/p.pv if p.pv else None
        eac=bac/cpi if cpi else None
        out.append(dict(month=p.month,pv=p.pv,ev=p.ev,ac=p.ac,
                        cv=p.ev-p.ac,sv=p.ev-p.pv,cpi=cpi,spi=spi,
                        eac=eac,vac=bac-eac if eac is not None else None))
        last=(p.month,p.pv,p.ev,p.ac)
    return out

def read_periods(path):
    with open(path,newline="") as f:
        return [Period(int(r["month"]),float(r["pv"]),float(r["ev"]),float(r["ac"])) for r in csv.DictReader(f)]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,help="CSV columns: month,pv,ev,ac (cumulative dollars)")
    parser.add_argument("--bac",type=float,default=BAC)
    parser.add_argument("--output",type=Path,help="Write calculated metrics to CSV")
    args=parser.parse_args()
    rows=analyze(read_periods(args.input) if args.input else PERIODS,args.bac)
    print("Month | CPI   | SPI   | CV ($)    | SV ($)    | EAC ($)")
    for r in rows:
        fmt=lambda x,format_spec: format(x,format_spec) if x is not None else "N/A"
        print(f"{r['month']:5} | {fmt(r['cpi'],'.3f'):5} | {fmt(r['spi'],'.3f'):5} | "
              f"{r['cv']:9,.0f} | {r['sv']:9,.0f} | {fmt(r['eac'],',.0f')}")
    if args.output and rows:
        with args.output.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)

if __name__=="__main__": main()
