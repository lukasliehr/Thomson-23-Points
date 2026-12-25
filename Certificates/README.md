# Certificates

The computational part of the proof consists of the statements that
[AnalyticArguments/analytic_arguments.pdf](../AnalyticArguments/analytic_arguments.pdf) calls
certificates. Each of them is established by exact data on which the Lean kernel evaluates a
checker. The checkers and the theorems that derive a mathematical statement from an accepted check
are in [LeanCode](../LeanCode). This folder holds the data: 10,218 Lean modules in 36 compressed
archives.

The modules are modules of the Lake library `T23`. The file `<Name>.lean` in an archive
`Certificates/<folder>/<family>.tar.xz` is the module `T23.<Name>`, and Lean needs it as
`LeanCode/T23/<Name>.lean`; the program [unpack.py](unpack.py) writes these files. The folders and
archives only sort the modules, and the name of a module is unique.

| Folder | Statement | Modules | MB | Main theorems |
| --- | --- | ---: | ---: | --- |
| [Reference](Reference) | The comparison near the configuration $X$ of the theorem: the data of two certificates, each with a positive semidefinite matrix of order 207 (Section 5) | 8 | 0.7 | `T23.Ref.Cert.psdA`, `T23.Ref.Cert.psdB`, `T23.Ref.compareA`, `T23.Ref.compareB` |
| [Grid](Grid) | Tables of lower bounds for the angles of a spherical triangle and for the other functions of a face, at the 115,240 nodes of three grids. All energy bounds for triangulations use them (Section 8) | 12 | 2.5 | `T23.Face.tabs`, `T23.Face.cred_sound` |
| [Classes](Classes) | Energy bounds for all triangulations with given numbers of vertices of each degree. They exclude all but twelve classes with a vertex of degree eight or more (files `Eight…`; Section 9) and all but 36 of the other classes (files `GenKa…`, `GenKF…`), and they give the prices for the search in 21 classes (the other files `GenK…`, and `GenP…` for the classes with a vertex of degree eight; Section 10) | 1,333 | 2.4 | `T23.C8.parts`, `T23.GenKF06.shut`, `T23.GenK53.slk`, `T23.C8.P21.price` |
| [Search](Search) | The searches in the 48 remaining classes, 158 million steps. They give 752,561 triangulations: 341,509 in the 36 classes whose degrees are at most seven (files `GenC…`) and 411,052 in the twelve classes with one vertex of degree eight (files `GenE…`). The two digits after `GenC` and `GenE` are the class (Section 11) | 4,387 | 149 | `T23.Gen.C50.among`, `T23.Gen.E31.among` and the same theorem for the other classes |
| [Hulls](Hulls) | Bounds that exclude all but 148 of the 752,561 triangulations: the test with nine labels (files `HullCert9…`), which leaves 7,310, and the bounds with a price for every edge, for some triangulations with separate cases for long and short edges (files `HullCertP…`). The files `HullCertPG…` contain functions that several of these bounds share (Section 12) | 1,940 | 154 | `T23.Nine.K50.b0`, `T23.Nine.E00.b0`, `T23.HC1.PA03.n0`, `T23.ClassD50.done` |
| [NearHulls](NearHulls) | The 147 triangulations other than that of $X$ that remain: the lists of cases, which say which edges can be longer than $0.98$ (files `HullCertPR…`), the 6,987 pieces, which are bounds for prescribed intervals of the edges (files `HcH…`, `HcP…`, `HcT…`), and the conclusions (files `HcO…`). The number after the letters is that of the triangulation (Section 13) | 2,413 | 301 | `T23.HC1.PR1.list`, `T23.Hc.H1.out`, `T23.Hc.out` |
| [Pieces](Pieces) | The triangulation of $X$: 1,363 pieces (files `CovP…`), the subdivision of the ranges of the edges with 21,912 parts (files `CovX…`, `Cov23…`), and tables that all pieces share (files `OneOutT`, `OneAxT`; Section 14) | 125 | 33 | `T23.Cov.pieces` |

The sections are those of
[AnalyticArguments/analytic_arguments.pdf](../AnalyticArguments/analytic_arguments.pdf). A
*triangulation* is a triangulation of the sphere with 23 vertices, 63 edges and 42 faces; the convex
hull of a global minimizer of the energy gives one, and the certificates of the folders `Classes`,
`Search`, `Hulls`, `NearHulls` and `Pieces` show that it is the one of $X$. The *class* of a
triangulation is given by its numbers of vertices of degree four and of degree seven. The
certificates for the critical point, for the distances, for the supporting planes and for the convex
hull (Sections 4, 6 and 7) have their data in the modules of [LeanCode/T23](../LeanCode/T23).

The third column gives the number of modules, the fourth the size of the archives. An archive
`<family>.tar.xz` contains the modules whose names begin with `<family>`, and a large family is
divided into several archives `<family>-1.tar.xz`, `<family>-2.tar.xz` and so on. There are these
exceptions: `HullCert9R` contains also the modules `HullCert9M…`, `HcP` the modules `HcT…`, `CovT`
the modules `CovX…` and `Cov23…`, `OneTables` consists of `OneOutT` and `OneAxT`, and `HullCertP`
does not contain the modules `HullCertPG…` and `HullCertPR…`, which have their own archives.

## Data modules

A data module contains natural numbers, most of them in hexadecimal notation (`hex% "…"`) or as text
over an alphabet of 64 characters (`packed "…"`), definitions that arrange them, and theorems that
the Lean kernel proves by evaluating a checker on the data: theorems of the form
`check data = true := by decide +kernel`. Some modules contain only data, and the theorems are in
other modules of their family. All of them were written by programs. The header of a module often
names its program; the programs are not part of this repository, and nothing in the verification
depends on them: Lean checks the modules as they are.

The unpacked modules have 1.7 GB, the 36 archives 642 MB. The largest archive is
`Search/GenC-2.tar.xz` with 31 MB.

## Unpacking

Lean needs the data modules as `.lean` files in `LeanCode/T23`. From the root of the repository:

```sh
python3 Certificates/unpack.py
```

This writes the modules of all archives into `LeanCode/T23` and then compares all 10,883 modules of
the three libraries with [MANIFEST.sha256](MANIFEST.sha256), which lists the SHA-256 of every
module, a data module in its unpacked form. It takes less than a minute and needs Python 3 only.

```sh
python3 Certificates/unpack.py --check    # only compare the modules with the manifest
python3 Certificates/unpack.py --clean    # remove the unpacked modules again
```

On Linux the comparison can also be made from the root of the repository by
`sha256sum --quiet -c Certificates/MANIFEST.sha256`. The file
[LeanCode/T23/.gitignore](../LeanCode/T23/.gitignore) keeps the unpacked modules out of the
repository.
