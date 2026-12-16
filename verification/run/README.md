# Combined verification on Worldstream

[Source revision](https://github.com/lukasliehr/Thomson-23-Points/tree/4536096ad973dddecf3cca77d64c4e58e8be81fc) · [Verification guide](../../VERIFICATION.md) · [Proof](../../PROOF.md)

The run started on 16 December 2026 at 12:14:50 CET from a fresh extraction on Worldstream. Four stages are recorded here so far. The other stages are still running. In particular all 14,470 exterior records passed in [one verification](exterior.log) without a scalar fallback. The [local computation](inputs.log) reproduced the 100-decimal energy bracket.

The [revision](revision) pins the code and certificates. This command uses its [tree hash](tree) and fixes the original timestamp. Its output reproduced the tested archive byte for byte with Git 2.47.3. The [checksum](check.sha256) applies to that snapshot only. The later documentation and audit materials are separate.

~~~bash
git archive --mtime=@1797419675 --prefix=Thomson-23-Points/ aebdb686118c8319c91e82e39693f831b7f48b5d | gzip -n -1 >check.tar.gz
sha256sum -c verification/run/check.sha256
~~~

If Git or gzip changes the container metadata, compare the extracted files to the pinned tree. A checksum records which bytes were used and cannot replace arithmetic verification.

The logs preserve the terminology of the individual checkers. A line saying that cases remain open records the output of one step before its successors run. The list of 17 in the inputs log feeds the terminal proof, which leaves two cases for the exterior verifier.
