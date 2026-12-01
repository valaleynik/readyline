import type { Metadata } from "next";
import { Site } from "../../../components/marketing/Chrome";
import SampleDashboard from "../../../components/marketing/SampleDashboard";
import data from "../../../data/bank.json";
import type { ExportedBank } from "../../../../src/content/export";

export const metadata: Metadata = {
  title: "Sample agency dashboard",
  description: "Try the Readyline agency dashboard with a fictional team of new agents studying for the New Jersey Life exam.",
  alternates: { canonical: "/for-agencies/sample" },
};

const bank = data as unknown as ExportedBank;
const factsTotal = new Set(bank.items.map((i) => i.factId)).size;

export default function SamplePage() {
  return (
    <Site>
      <div className="ws-sample-bar">
        <div className="ws-wrap">
          <p>
            <strong>Sample dashboard.</strong> The agents below are fictional. Click around: buttons explain what they'd do.
          </p>
          <a href="/for-agencies#request" className="ws-btn ws-btn--go ws-btn--sm">
            Request agency access
          </a>
        </div>
      </div>
      <div className="ws-wrap ws-sample">
        <SampleDashboard blueprint={bank.blueprint} factsTotal={factsTotal} />
      </div>
    </Site>
  );
}
