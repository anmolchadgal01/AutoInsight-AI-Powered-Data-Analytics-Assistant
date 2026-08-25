function InsightCard({ insight }) {

  if (!insight) {
    return null;
  }

  return (
    <div className="rounded-2xl border border-emerald-500/30 bg-slate-900/80">

      <div className="flex items-center gap-3 border-b border-slate-700/70 px-5 py-4">

        <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-500/10 text-lg">
          💡
        </div>

        <div>
          <h3 className="font-semibold text-emerald-400">
            Business Insight
          </h3>

          <p className="text-xs text-slate-400">
            AI-generated summary
          </p>
        </div>

      </div>

      <div className="px-5 py-5">

        <p className="leading-7 text-slate-300">
          {insight}
        </p>

      </div>

    </div>
  );
}

export default InsightCard;