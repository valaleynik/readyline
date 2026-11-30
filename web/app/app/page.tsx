import type { Metadata } from "next";
import AuthGate from "../../components/AuthGate";
import data from "../../data/bank.json";
import type { ExportedBank } from "../../../src/content/export";

export const metadata: Metadata = { title: "Study", robots: { index: false, follow: false } };

export default function StudyPage() {
  return <AuthGate data={data as unknown as ExportedBank} />;
}
