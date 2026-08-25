import { useState } from "react";
import { askQuestion } from "../services/api";

import AnswerCard from "./AnswerCard";
import InsightCard from "./InsightCard";
import ChartCard from "./ChartCard";
import TypingLoader from "./TypingLoader";

function AskAI() {
  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    if (!question.trim() || loading) return;

    const currentQuestion = question.trim();

    setLoading(true);

    try {
      const data = await askQuestion(currentQuestion);

      // Replace the previous result instead of
      // adding another conversation card.
      setResponse({
        ...data,
        question: data.question || currentQuestion,
      });

      setQuestion("");
    } catch (error) {
      console.error("Ask AI Error:", error);

      // Show a clean frontend error
      setResponse({
        question: currentQuestion,
        type: "error",
        answer:
          "Something went wrong while analyzing your data.",
        chart: null,
        insight:
          "Please try asking your question again.",
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>

      {/* ================================================= */}
      {/* HEADER */}
      {/* ================================================= */}

      <div className="mb-6">

        <div className="flex items-center gap-3">

          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-cyan-500/10 text-xl">
            🤖
          </div>

          <div>

            <h2 className="text-2xl font-bold text-cyan-400">
              Ask Your Data
            </h2>

            <p className="mt-1 text-sm text-slate-400">
              Ask questions in natural language and get
              AI-powered analysis.
            </p>

          </div>

        </div>

      </div>


      {/* ================================================= */}
      {/* INPUT */}
      {/* ================================================= */}

      <div className="flex gap-3">

        <input
          type="text"
          placeholder="Example: Show survival rate by gender"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              handleAsk();
            }
          }}
          disabled={loading}
          className="min-w-0 flex-1 rounded-xl border border-slate-700 bg-slate-800/80 px-5 py-4 text-white outline-none transition-all placeholder:text-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/10 disabled:opacity-60"
        />

        <button
          onClick={handleAsk}
          disabled={loading || !question.trim()}
          className="rounded-xl bg-cyan-500 px-7 font-semibold text-white transition-all hover:bg-cyan-400 hover:shadow-lg hover:shadow-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {loading ? "..." : "Ask AI"}
        </button>

      </div>


      {/* ================================================= */}
      {/* LOADING */}
      {/* ================================================= */}

      {loading && (
        <div className="mt-6">
          <TypingLoader />
        </div>
      )}


      {/* ================================================= */}
      {/* LATEST RESPONSE */}
      {/* ================================================= */}

      {!loading && response && (

        <div className="mt-8 space-y-5">

          {/* --------------------------------------------- */}
          {/* QUESTION */}
          {/* --------------------------------------------- */}

          <div className="rounded-2xl border border-slate-700 bg-slate-800/70 p-5">

            <div className="mb-3 flex items-center gap-2">

              <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-cyan-500/10">
                💬
              </div>

              <span className="text-sm font-semibold text-cyan-400">
                Your Question
              </span>

            </div>

            <p className="leading-7 text-slate-300">
              {response.question}
            </p>

          </div>


          {/* --------------------------------------------- */}
          {/* ANSWER */}
          {/* --------------------------------------------- */}

          {response.answer &&
            (
              typeof response.answer !== "object" ||
              Object.keys(response.answer).length > 0
            ) && (

              <AnswerCard
                answer={response.answer}
              />

          )}


          {/* --------------------------------------------- */}
          {/* CHART */}
          {/* --------------------------------------------- */}

          {response.chart && (

            <ChartCard
              chart={response.chart}
            />

          )}


          {/* --------------------------------------------- */}
          {/* BUSINESS INSIGHT */}
          {/* --------------------------------------------- */}

          {response.insight && (

            <InsightCard
              insight={
                typeof response.insight === "string"
                  ? response.insight
                  : response.insight?.insight
              }
            />

          )}

        </div>

      )}

    </div>
  );
}

export default AskAI;