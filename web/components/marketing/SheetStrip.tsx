/** A strip of answer-sheet rows whose bubbles fill in one after another on load. Decoration only. */
const ROWS = [2, 1, 3, 0, 2, 1, 0, 3, 1, 2, 0, 2];

export default function SheetStrip() {
  return (
    <div className="ws-sheet-strip" aria-hidden="true">
      <div className="ws-wrap">
        {ROWS.map((ans, r) => (
          <div className="ws-row" key={r}>
            <span className="ws-row__n">{r + 1}</span>
            {"ABCD".split("").map((l, k) => (
              <i key={l} className={k === ans ? "on" : undefined} style={k === ans ? ({ "--d": r } as React.CSSProperties) : undefined}>
                {k === ans ? "" : l}
              </i>
            ))}
          </div>
        ))}
      </div>
    </div>
  );
}
