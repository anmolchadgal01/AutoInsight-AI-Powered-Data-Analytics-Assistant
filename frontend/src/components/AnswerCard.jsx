import { motion } from "framer-motion";

function AnswerCard({ answer }) {
  if (
    answer === null ||
    answer === undefined ||
    answer === ""
  ) {
    return null;
  }

  // --------------------------------------------------
  // STRING / NUMBER / BOOLEAN
  // --------------------------------------------------

  if (
    typeof answer === "string" ||
    typeof answer === "number" ||
    typeof answer === "boolean"
  ) {
    return (
      <div className="overflow-hidden rounded-2xl border border-cyan-500/40 bg-slate-900/80 shadow-xl">

        {/* Header */}
        <div className="flex items-center gap-3 border-b border-slate-700/70 bg-slate-800/60 px-5 py-4">

          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-cyan-500/10 text-lg">
            📊
          </div>

          <div>
            <h3 className="font-semibold text-cyan-400">
              Answer
            </h3>

            <p className="text-xs text-slate-400">
              Analysis result
            </p>
          </div>

        </div>

        <div className="p-5">
          <div className="rounded-xl bg-slate-800/80 p-5 text-center text-lg font-semibold text-cyan-400">
            {String(answer)}
          </div>
        </div>

      </div>
    );
  }

  // --------------------------------------------------
  // ARRAY
  // --------------------------------------------------

  if (Array.isArray(answer)) {
    return (
      <div className="overflow-hidden rounded-2xl border border-cyan-500/40 bg-slate-900/80 shadow-xl">

        <div className="flex items-center gap-3 border-b border-slate-700/70 bg-slate-800/60 px-5 py-4">

          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-cyan-500/10 text-lg">
            📊
          </div>

          <div>
            <h3 className="font-semibold text-cyan-400">
              Answer
            </h3>

            <p className="text-xs text-slate-400">
              Analysis result
            </p>
          </div>

        </div>

        <div className="space-y-3 p-5">

          {answer.map((item, index) => (

            <motion.div
              key={index}
              initial={{ opacity: 0, y: 5 }}
              animate={{ opacity: 1, y: 0 }}
              className="rounded-xl bg-slate-800/80 p-4 text-slate-200"
            >
              {typeof item === "object"
                ? JSON.stringify(item)
                : String(item)}
            </motion.div>

          ))}

        </div>

      </div>
    );
  }

  // --------------------------------------------------
  // OBJECT / DICTIONARY
  // --------------------------------------------------

  if (typeof answer === "object") {

    return (
      <div className="overflow-hidden rounded-2xl border border-cyan-500/40 bg-slate-900/80 shadow-xl">

        {/* Header */}
        <div className="flex items-center gap-3 border-b border-slate-700/70 bg-slate-800/60 px-5 py-4">

          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-cyan-500/10 text-lg">
            📊
          </div>

          <div>
            <h3 className="font-semibold text-cyan-400">
              Answer
            </h3>

            <p className="text-xs text-slate-400">
              Analysis result
            </p>
          </div>

        </div>

        {/* Results */}
        <div className="space-y-3 p-5">

          {Object.entries(answer).map(
            ([key, value], index) => (

              <motion.div
                key={key}
                initial={{ opacity: 0, y: 5 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{
                  duration: 0.2,
                  delay: index * 0.05,
                }}
                className="flex items-center justify-between rounded-xl bg-slate-800/80 px-5 py-4"
              >

                {/* Label */}
                <span className="font-medium capitalize text-slate-200">
                  {key}
                </span>

                {/* Value */}
                <span className="rounded-full bg-cyan-500/10 px-4 py-2 font-semibold text-cyan-400">
                  {typeof value === "object"
                    ? JSON.stringify(value)
                    : String(value)}
                </span>

              </motion.div>

            )
          )}

        </div>

      </div>
    );
  }

  // --------------------------------------------------
  // FALLBACK
  // --------------------------------------------------

  return (
    <div className="rounded-xl bg-slate-800 p-5 text-slate-300">
      {String(answer)}
    </div>
  );
}

export default AnswerCard;