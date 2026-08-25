import { useState } from "react";
import { uploadCSV, getProfile } from "../services/api";
import DatasetSummary from "./DatasetSummary";
import ProfileCard from "./ProfileCard";
import AskAI from "./AskAI";

function UploadBox() {
  const [file, setFile] = useState(null);
  const [datasetInfo, setDatasetInfo] = useState(null);
  const [profile, setProfile] = useState(null);
  const [message, setMessage] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setMessage("Please select a CSV file.");
      return;
    }

    try {
      console.log("🚀 Uploading CSV...");

      // Upload CSV
      const data = await uploadCSV(file);
      console.log("✅ Upload Success:", data);

      setDatasetInfo(data);

      console.log("📊 Calling /profile...");

      // Fetch profile
      const profileData = await getProfile();
      console.log("✅ Profile Success:", profileData);

      setProfile(profileData);

      setMessage("");
    } catch (error) {
      console.error("❌ Error:", error);

      if (error.response) {
        console.log("Status:", error.response.status);
        console.log("Response:", error.response.data);

        if (error.response.data.detail) {
          setMessage(error.response.data.detail);
        } else {
          setMessage("Backend error.");
        }
      } else {
        setMessage(error.message);
      }
    }
  };

  return (
    <div className="bg-slate-900 rounded-2xl shadow-xl p-10 w-full max-w-2xl text-center">
      <h2 className="text-4xl font-bold text-cyan-400">
        AutoInsight 🚀
      </h2>

      <p className="mt-6 text-lg text-slate-300">
        AI-Powered Data Analytics Assistant
      </p>

      <p className="mt-2 text-slate-500">
        Upload a CSV file and ask questions in natural language.
      </p>

      <div className="mt-10">
        <input
          type="file"
          accept=".csv"
          onChange={(e) => setFile(e.target.files[0])}
          className="
            block
            w-full
            text-slate-300
            file:mr-4
            file:rounded-lg
            file:border-0
            file:bg-cyan-500
            file:px-4
            file:py-2
            file:text-white
            hover:file:bg-cyan-600
          "
        />
      </div>

      <button
        onClick={handleUpload}
        className="
          mt-8
          rounded-lg
          bg-cyan-500
          px-8
          py-3
          font-semibold
          text-white
          transition
          hover:bg-cyan-600
        "
      >
        Upload CSV
      </button>

      {message && (
        <p className="mt-6 text-red-400 font-medium">
          {message}
        </p>
      )}

      <DatasetSummary data={datasetInfo} />

      <ProfileCard profile={profile} />

    </div>
  );
}

export default UploadBox;