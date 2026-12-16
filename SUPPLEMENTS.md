# Additional material for the 23-point proof

[Verified release and archives](https://github.com/lukasliehr/Thomson-23-Points/releases/tag/n23-cap-verified) · [Proof](PROOF.md) · [Full verification](VERIFICATION.md)

The [verified tag](https://github.com/lukasliehr/Thomson-23-Points/tree/n23-cap-verified) contains the proof, signed records and complete run logs. The additions on the main branch preserve that replay and include the following optional results and discovery tools. They do not enter the reported verification time or the 14,470 exterior-leaf count.

## Extra interval calculations

Write $u,v$ for the minimum product in each of orbits 37 and 38, respectively, scaled by 1,024, and $M$ for the [maximum eligible score](PROOF.md#5-removing-the-two-hypotheses). Each row uses the previously established geometric and graph hypotheses. The rows overlap.

| Additional calculation | Verified leaves | Files |
|---|---:|---|
| Products in orbit 37 exceed $432/1024$ | 483 | [Argument and records](productbounds/README.md), [log](productbounds/check.log) |
| Nonedge products are below $0.520$ | 70 | [Geometry](productbounds/HINGES.md), [records](productbounds/nonedges.xz) |
| $u\ge483$, $v\ge485$, $125\le M\le150$ | 1,051 | [Tree](beyond/blocks/mid150.xz), [log](beyond/logs/mid150) |
| $483\le u\le508$, $v\ge485$, $M\le125$ | 1,126 | [Orbit 37](stem37/README.md), [log](stem37/proof.log) |
| $u\ge483$, $455\le v\le485$, $M\le180$ | 1,334 | [Orbit 38](stem38/README.md), [log](stem38/prooflogs/trigger38-150-180) |
| Four test boxes using positive and negative edge deviations | 4 | [Quadratic comparison](orthant/README.md), [two-kernel log](orthant/test.log) |

The middle score interval uses the same [checker](beyond/bridge.py) as the seven higher cases. There are three references to the earlier score bound. If $u\ge483$ and $v\ge485$, the [higher comparisons](beyond/logs/march150) already exclude $M\ge150$. The additional middle interval gives $M<125$. The supplementary orbit-37 tree now excludes $u\le508$. Thus the remaining configurations satisfy the sufficient condition $u\ge508$, $v\ge485$ of the main proof. This provides a second way to cover part of the final region. No coverage beyond the four named boxes is asserted for the split-deviation experiment.

On Worldstream, after the main hypotheses have been established, run from a clean checkout with the same environment as in the [verification guide](VERIFICATION.md).

~~~bash
JOBS=8 bash supplements.sh
~~~

## How the witnesses were found

* [Candidate discovery](candidate/discovery/README.md) and [hinge discovery](endgame/discovery/README.md) describe the numerical searches for the local and two-face comparisons.
* [Late search](search/FINAL.md) documents the final search code, numerical starting data, and packers. The [orbit-37 notes](stem37/SEARCH.md) derive the change in centers used during numerical fitting.
* The [split-deviation fitter](orthant-search/README.md) is an alternative method for individual boxes.

## Earlier stages

The repository includes material cited by the development notes, including [marked-pair searches](anchored/explore/README.md), [cycle searches](distances/ring/README.md), [hull experiments](experiments/README.md), [angular comparisons](angles/README.md), [degree-ten transfers](charges/README.md), and the earlier [joint comparison](link/README.md). The original signed streams in [stage3/proofs](stage3/proofs/) and [link/certs](link/certs/) support the old [129-graph checkpoint](GLOBAL.md). The final driver uses the compact graph records. The [reference excerpts](references/study/SCOPE.md) document earlier methods.

Use the tagged proof for a compact download. Intermediate investigations include unsuccessful proposals and superseded counts. The current proof relies on the [published verification schedule](VERIFICATION.md).
