function ProfileCard({ profile }) {
    if (!profile) return null;
  
    return (
      <div className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6 text-left">
        <h2 className="mb-6 text-2xl font-bold text-cyan-400">
          📊 Dataset Profile
        </h2>
  
        <div className="space-y-6">
  
          <div>
            <h3 className="font-semibold text-white mb-2">
              Numeric Columns
            </h3>
  
            <div className="flex flex-wrap gap-2">
              {profile.numeric_columns.map((col) => (
                <span
                  key={col}
                  className="rounded-full bg-cyan-600 px-3 py-1 text-white text-sm"
                >
                  {col}
                </span>
              ))}
            </div>
          </div>
  
          <div>
            <h3 className="font-semibold text-white mb-2">
              Categorical Columns
            </h3>
  
            <div className="flex flex-wrap gap-2">
              {profile.categorical_columns.map((col) => (
                <span
                  key={col}
                  className="rounded-full bg-purple-600 px-3 py-1 text-white text-sm"
                >
                  {col}
                </span>
              ))}
            </div>
          </div>
  
        </div>
      </div>
    );
  }
  
  export default ProfileCard;