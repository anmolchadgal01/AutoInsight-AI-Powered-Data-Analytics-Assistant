import Navbar from "../components/Navbar";
import UploadBox from "../components/UploadBox";

function Home() {
  return (
    <div className="min-h-screen bg-slate-950">
      <Navbar />

      <div className="flex items-center justify-center py-20">
        <UploadBox />
      </div>
    </div>
  );
}

export default Home;