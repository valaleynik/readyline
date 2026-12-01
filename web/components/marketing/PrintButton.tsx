"use client";
export default function PrintButton() {
  return (
    <button type="button" className="ws-btn ws-btn--plain ws-kit__print" onClick={() => window.print()}>
      Save as PDF
    </button>
  );
}
