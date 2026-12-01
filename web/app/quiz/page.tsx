import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import QuizFlow from "../../components/marketing/QuizFlow";
import { quizPassPercent, quizScoredItems, sampleQuiz } from "../../lib/quiz";

export const metadata: Metadata = {
  title: "Free NJ Life Producer practice quiz",
  description:
    "Take a free 10-question practice quiz for the New Jersey Life Producer exam. See your score by section in about five minutes. No account needed.",
  alternates: { canonical: "/quiz" },
};

export default function QuizPage() {
  return (
    <Site focus>
      <div className="ws-wrap ws-quiz-wrap">
        <QuizFlow questions={sampleQuiz()} passPercent={quizPassPercent} scoredItems={quizScoredItems} />
      </div>
    </Site>
  );
}
