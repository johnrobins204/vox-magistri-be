import { boundedJson } from "../adminCardLogic";
import type { ReceiptViewModel } from "../types";

interface ReceiptSummaryProps {
  receipt: ReceiptViewModel;
}

export function ReceiptSummary({ receipt }: ReceiptSummaryProps) {
  return (
    <div className="receipt-summary">
      {!receipt.receiptTurn && (
        <div className="receipt-diagnostic">Unknown turn identity</div>
      )}
      {receipt.prompt && (
        <div>
          <strong>Final intent:</strong> {receipt.prompt}
        </div>
      )}
      {receipt.plan && (
        <div>
          <strong>Committed plan:</strong>{" "}
          <span>{boundedJson(receipt.plan)}</span>
        </div>
      )}
      {receipt.outcomesCount !== null && (
        <div>
          <strong>Ordered outcomes:</strong> {receipt.outcomesCount}
        </div>
      )}
      {receipt.toolResultsCount !== null && (
        <div>
          <strong>Tool/slash results:</strong> {receipt.toolResultsCount}
        </div>
      )}
      {receipt.actionEvidenceCount !== null && (
        <div>
          <strong>Action evidence:</strong> {receipt.actionEvidenceCount}
        </div>
      )}
      {receipt.stateResult && (
        <div>
          <strong>State result:</strong> {boundedJson(receipt.stateResult)}
        </div>
      )}
      {receipt.audit && (
        <div>
          <strong>Audit:</strong> {boundedJson(receipt.audit)}
        </div>
      )}
      {!receipt.hasResolution && (
        <div className="receipt-diagnostic">
          Resolution evidence unavailable
        </div>
      )}
      <details className="receipt-evidence">
        <summary>Show your work</summary>
        <pre>{boundedJson(receipt.jsonEvidence)}</pre>
      </details>
    </div>
  );
}
