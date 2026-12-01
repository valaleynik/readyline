"use client";
/** The real dashboard component, fed fictional agents. Actions explain instead of changing anything. */
import { useCallback } from "react";
import AgencyDashboard from "../AgencyDashboard";
import { sampleAgency } from "../../lib/agencySample";
import type { Blueprint } from "../../../src/engine/types";

export default function SampleDashboard({ blueprint, factsTotal }: { blueprint: Blueprint; factsTotal: number }) {
  const load = useCallback(async () => ({ agencies: [sampleAgency(blueprint, factsTotal)] }), [blueprint, factsTotal]);
  const none = async () => null;
  return <AgencyDashboard load={load} blueprint={blueprint} sample onRotate={none} onRemove={none} onTarget={none} />;
}
