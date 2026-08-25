// import Home from "./pages/Home";

// function App() {
//   return <Home />;
// }
// export default App;
// function App() {
//   return (
//     <div className="min-h-screen bg-slate-950 flex items-center justify-center">
//       <div className="bg-slate-900 rounded-2xl shadow-xl p-10 w-full max-w-2xl text-center">

//         <h1 className="text-5xl font-bold text-cyan-400">
//           AutoInsight 🚀
//         </h1>

//         <p className="text-slate-300 mt-6 text-lg">
//           AI-Powered Data Analytics Assistant
//         </p>

//         <p className="text-slate-500 mt-2">
//           Upload a CSV file and ask questions in natural language.
//         </p>

//         <div className="mt-10">
//           <input
//             type="file"
//             accept=".csv"
//             className="block w-full text-slate-300
//             file:mr-4
//             file:rounded-lg
//             file:border-0
//             file:bg-cyan-500
//             file:px-4
//             file:py-2
//             file:text-white
//             hover:file:bg-cyan-600"
//           />
//         </div>

//         <button
//           className="mt-8 bg-cyan-500 hover:bg-cyan-600
//           text-white px-8 py-3 rounded-lg font-semibold transition"
//         >
//           Upload CSV
//         </button>

//       </div>
//     </div>
//   );
// }

// export default App;



import { motion } from "framer-motion";

import Navbar from "./components/Navbar";
import UploadBox from "./components/UploadBox";
import DatasetSummary from "./components/DatasetSummary";
import ProfileCard from "./components/ProfileCard";
import AskAI from "./components/AskAI";

import "./App.css";

function App() {
  return (
    <div className="min-h-screen bg-slate-950 text-white">

      <Navbar />

      <main className="mx-auto max-w-7xl px-6 py-8">

        <motion.div
          initial={{ opacity: 0, y: 25 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="grid gap-8 lg:grid-cols-12"
        >

          {/* LEFT PANEL */}
          <aside className="space-y-6 lg:col-span-4">

            <UploadBox />

            <DatasetSummary />

            <ProfileCard />

          </aside>

          {/* RIGHT PANEL */}
          <section className="lg:col-span-8">

            <AskAI />

          </section>

        </motion.div>

      </main>

    </div>
  );
}

export default App;