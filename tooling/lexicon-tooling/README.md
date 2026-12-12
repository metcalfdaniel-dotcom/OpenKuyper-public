# Current integration

The consolidated lexicon is now the sole lexicon source for this local tooling. Read `LEXICON-INTEGRATION.md` and `lexicon/README.md` first. The older refinement report below describes the earlier pilot; its old multi-lexicon references are superseded. Refresh/live tests require the connected Notion CLI; this is not a production deployment.

# OpenKuyper source-linked audit pilot

Read REFINEMENT-REPORT.md first. This package is report-only, not a deployed production pipeline.

The 26 labels are provisional AI judgments. No real editorial approvals exist.

Run the self-contained tests from this directory:

```sh
python3 test_refinement.py
```

Only Python standard-library modules are required for the packaged tests. They use the supplied evidence packets, section snapshots, original corpus-findings export, and transfer sample. The build script is retained for provenance; rebuilding from source images additionally requires the original canonical-image cache and original battery exports. Images are not redistributed; persistent page links and hashes are supplied.

Synthetic approval dictionaries are test fixtures, not an authentication or authorization mechanism. There is no network writer or publishing function.
