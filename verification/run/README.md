# Combined verification on Worldstream

[Source revision](https://github.com/lukasliehr/Thomson-23-Points/tree/4536096ad973dddecf3cca77d64c4e58e8be81fc) · [Verification guide](../../VERIFICATION.md) · [Proof](../../PROOF.md)

**All eight stages passed.** The clean run began on 16 December 2026 at 12:14:50 CET and finished at 13:18:54 CET on Worldstream. The [elapsed time](summary.json) was **3,843.171 seconds** (1 h 4 min 3 s, rounded). Total reported process time was approximately 8.25 CPU hours. This is the time to compile and verify the proof using the supplied witnesses on a shared machine.

[Stage exit records](progress) · [Machine-readable summary](summary.json) · [Overall exit status](status) · [Worker settings](resources)

| Stage | Verified result | Wall time in seconds |
|---|---|---:|
| [Bulk](bulk.log) | All 400 partitions, with 5,391, 212 and zero survivors in the three bands | 3831.149 |
| [Compact](compact.log) | 24,539 complete records, 2,867 initial partial exclusions, 7,785 continuation leaves and 43 final leaves on graph 486 | 3678.345 |
| [Endpoint](endpoint.log) | 1,400 signed leaves and the 341 local upper patterns | 3252.911 |
| [Exterior](exterior.log) | 14,470 signed leaves, including every continuation and the last 3,209 orbit-37 leaves | 2880.603 |
| [Inputs](inputs.log) | Local energy bracket, geometric lemmas, face and chamber checks | 2799.281 |
| [Shared](shared.log) | Ten degree-triple inequalities | 671.278 |
| [Regular](regular.log) | All 20 regular graph records | 322.280 |
| [Audit](audit.log) | Degree exclusion and final coverage identities | 10.616 |

The first seven stages ran concurrently, followed by the audit. Their wall times cannot be added. In an [extra check](streams.log) the fresh counts and SHA-256 digests agreed with the ledger for every one of the 2,800 streams. The final keys also agreed in order, and both regular graph files were byte-identical.

The [revision](revision) pins the code and certificates. This command uses its [tree hash](tree) and fixes the original timestamp. Its output reproduced the tested archive byte for byte with Git 2.47.3. The [checksum](check.sha256) applies to that snapshot only. The later documentation and audit materials are separate.

~~~bash
git archive --mtime=@1797419675 --prefix=Thomson-23-Points/ aebdb686118c8319c91e82e39693f831b7f48b5d | gzip -n -1 >check.tar.gz
sha256sum -c verification/run/check.sha256
~~~

If Git or gzip changes the container metadata, compare the extracted files to the pinned tree. A checksum records which bytes were used and cannot replace arithmetic verification.

The logs preserve the terminology of the individual checkers. A line saying that cases remain open records the output of one step before its successors run. The list of 17 in the inputs log feeds the terminal proof, which leaves two cases for the exterior verifier.
