import AnswerCard from "./AnswerCard";
import InsightCard from "./InsightCard";

function ChatBox({ messages }) {
  if (!messages.length) {
    return (
      <div className="mt-8 rounded-3xl border border-dashed border-slate-700 bg-slate-900 p-10 text-center">
        <div className="text-6xl mb-4">🤖</div>

        <h2 className="text-2xl font-bold text-white">
          Welcome to AutoInsight
        </h2>

        <p className="mt-3 text-slate-400">
          Ask questions about your dataset in natural language.
        </p>

        <div className="mt-8 flex flex-wrap justify-center gap-3">

          <span className="rounded-full bg-slate-800 px-4 py-2 text-slate-300">
            Show survival by gender
          </span>

          <span className="rounded-full bg-slate-800 px-4 py-2 text-slate-300">
            Average Fare
          </span>

          <span className="rounded-full bg-slate-800 px-4 py-2 text-slate-300">
            Age Distribution
          </span>

        </div>
      </div>
    );
  }

  return (
    <div className="mt-8 space-y-8">

      {messages.map((msg, index) => (
        <div key={index}>

          {/* User Message */}
          <div className="mb-5 flex justify-end">
            <div className="max-w-2xl rounded-3xl bg-cyan-500 px-6 py-4 text-white shadow-lg">
              <p className="font-semibold">👤 You</p>

              <p className="mt-2">{msg.question}</p>
            </div>
          </div>

          {/* AI Message */}
          <div className="flex justify-start">

            <div className="w-full max-w-4xl rounded-3xl border border-slate-700 bg-slate-900 p-6 shadow-xl">

              <div className="mb-6 flex items-center gap-3">

                <div className="flex h-12 w-12 items-center justify-center rounded-full bg-cyan-500 text-xl font-bold text-white">
                  AI
                </div>

                <div>
                  <h2 className="text-xl font-bold text-cyan-400">
                    AutoInsight
                  </h2>

                  <p className="text-sm text-slate-400">
                    AI Data Analyst
                  </p>
                </div>

              </div>

              <AnswerCard answer={msg.answer} />

              <InsightCard
                insight={
                  typeof msg.insight === "string"
                    ? msg.insight
                    : msg.insight?.insight
                }
              />

            </div>

          </div>

        </div>
      ))}

    </div>
  );
}

export default ChatBox;