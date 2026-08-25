function DatasetSummary({ data }) {
    if (!data) return null;
  
    return (
      <div className="mt-8 rounded-2xl border border-slate-800 bg-slate-800 p-6 text-left">
        <h2 className="mb-6 text-2xl font-bold text-green-400">
          ✅ Dataset Uploaded Successfully
        </h2>
  
        <div className="space-y-4 text-slate-300">
          <p>
            <span className="font-semibold text-cyan-400">📄 File:</span>{" "}
            {data.filename}
          </p>
  
          <p>
            <span className="font-semibold text-cyan-400">📊 Rows:</span>{" "}
            {data.rows}
          </p>
  
          <p>
            <span className="font-semibold text-cyan-400">📋 Columns:</span>{" "}
            {data.columns}
          </p>
  
          <div>
            <span className="font-semibold text-cyan-400">
              🧮 Column Names:
            </span>
  
            <div className="mt-3 flex flex-wrap gap-2">
              {data.column_names.map((column) => (
                <span
                  key={column}
                  className="rounded-full bg-slate-700 px-3 py-1 text-sm text-white"
                >
                  {column}
                </span>
              ))}
            </div>
          </div>
        </div>
      </div>
    );
  }
  
  export default DatasetSummary;