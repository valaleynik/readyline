import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import Unsubscribe from "../../components/marketing/Unsubscribe";

export const metadata: Metadata = { title: "Unsubscribe", robots: { index: false, follow: false } };

export default function UnsubscribePage() {
  return (
    <Site>
      <div className="ws-wrap ws-quiz-wrap">
        <Unsubscribe />
      </div>
    </Site>
  );
}
