# Source-owned evidence data

The project's [claim ledger](../../data/claim_ledger.yaml) records
quantitative manuscript claims. Its entries identify an evidence source,
such as a data artifact, test fixture, or formal model. The ledger is a
tracked source input. Generated evidence reports live under `output/`.

During [Stage 04](../rendering.md#run-the-pinned-renderer), the pinned
Template [ledger collector](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/validation/evidence_registry_collectors.py#L203-L248)
loads the ledger into the project evidence registry. The
[validation pipeline](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/validation/output/pipeline.py#L234-L283)
writes `output/reports/evidence_registry.json` and checks manuscript evidence
against it before generating `output/reports/validation_report.json`.
Successful Stage 04 then writes `output/reports/rendered_provenance.json`.
