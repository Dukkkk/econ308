"""Entry point. See README.md for sample and estimation conventions."""
import argparse
from pathlib import Path
from experiments import payroll_files,tail_files,simulate_and_close,tenure_diagnostics
from survey import survey_files
from bootstrap import run_bootstrap,panel_intervals
from plots import survey_plot,other_plots

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--lfs',type=Path,help='Original 2025 NSO Mongolian-language .dta file')
    p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'output')
    p.add_argument('--bootstrap',type=int,default=399,help='Set 0 to skip the cluster resampling')
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    root=Path(__file__).resolve().parent
    payroll_files(root/'data'/'wages_2024.csv',args.out)
    if args.lfs is None:
        print('Reproduced the 2024 payroll analysis. Supply --lfs for the 2025 survey analysis.')
        return
    raw,sample,models,parameters,_=survey_files(args.lfs,args.out)
    train=sample[sample.quarter<4];hold=sample[sample.quarter==4]
    tail_files(train,hold,models,parameters,args.out)
    simulate_and_close(models,parameters,hold,args.out)
    tenure_diagnostics(train,hold,parameters,args.out)
    survey_plot(models,hold,args.out)
    other_plots(args.out)
    if args.bootstrap>0:
        run_bootstrap(raw,sample,args.out,args.bootstrap)
        panel_intervals(raw,sample,parameters,args.out)
    print('Reproduced survey and payroll tables, simulations and figures in',args.out)

if __name__=='__main__':
    main()
