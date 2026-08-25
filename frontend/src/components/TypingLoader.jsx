function TypingLoader() {
    return (
      <div className="mt-8 flex items-center gap-4 rounded-3xl border border-slate-700 bg-slate-900 p-6 shadow-xl">
  
        {/* AI Avatar */}
        <div className="flex h-14 w-14 items-center justify-center rounded-full bg-cyan-500 text-xl font-bold text-white animate-pulse">
          AI
        </div>
  
        {/* Text */}
        <div>
  
          <h3 className="font-semibold text-cyan-400">
            AutoInsight is analyzing your dataset...
          </h3>
  
          <div className="mt-3 flex gap-2">
  
            <span className="h-3 w-3 animate-bounce rounded-full bg-cyan-400"></span>
  
            <span
              className="h-3 w-3 animate-bounce rounded-full bg-cyan-400"
              style={{ animationDelay: "0.15s" }}
            ></span>
  
            <span
              className="h-3 w-3 animate-bounce rounded-full bg-cyan-400"
              style={{ animationDelay: "0.3s" }}
            ></span>
  
          </div>
  
        </div>
  
      </div>
    );
  }
  
  export default TypingLoader;