# Numerical discovery for the candidate exclusions

See [the final searches](FINAL.md) for the exterior trees, later score bounds and a short test.

These are optional numerical search tools. [The interval replay](../paired/check.py) is independent of them. The integer proof records for each published case are already in the repository. Numerical optimization and the precise order of visited cells need not be reproduced.

Use Python 3, SciPy, NumPy, GCC with AVX-512, and the same environment as the main replay. Work on Worldstream in a fresh source copy. Run from this directory. The regular and angular-metric optimizers use ordinary floating point. The build obtains the directed checker separately from the proof sources.

~~~bash
export N23_BASE="$(cd .. && pwd)"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
bash build.sh
LIMIT=1 python3 -B triggers.py 37 38 49 example 1
~~~

This last command is a one-node smoke test. An unresolved first split is expected. All searches save restartable work in the directory named by their arguments.

## A complete step

The following example targets the transition from score 49 to 60, whose proof is already included. The two triggers are computed independently. Higher-score trees cover orbits 39 through 47. The common lower bound for orbit 37 is the integer 633 minus the upper score. Orbit 38 uses the integer 635 minus that score.

~~~bash
python3 -B triggers.py 37 49 60 first60 8
python3 -B triggers.py 38 49 60 second60 8
python3 -B paired.py 8 573
python3 -B tiers.py 573 8 3000
python3 -B export.py 49 60 mtree/first60 mtree/second60
~~~

Search limits can leave unresolved branches. The export script refuses to issue a complete level while there are missing children. Increase the task limits or depth and resume using the same parameters and directories. Use unique directory names for a different root. The optional final argument to the trigger search is a starting NumPy vector. Setting `SLOW=1` selects the original high-memory fitter. The default uses the same metric with a more compact temporary representation. The initial weights in `seeds/` affect only discovery.

To check a newly proposed level, add its numbered file to a separate copy of the `paired` directory with all the preceding levels. Run `bash paired/replay.sh --write` from the root of that copy. The checker derives the required list of branches and coverage from the previous levels. Never infer a proof from a successful numerical solver status, a small numerical gap, or the number of visited cells.
