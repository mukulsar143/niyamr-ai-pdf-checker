import { useState } from "react";
import { checkDocument } from "./api";
import ResultTable from "./ResultTable";

export default function App() {
  const [pdf, setPdf] = useState(null);
  const [rules, setRules] = useState(["The document must have a purpose section.", "The document must mention at least one date.", "The document must define at least one term."]);
  const [results, setResults] = useState([]);

  const handleCheck = async () => {
    if (!pdf) return alert("Upload a PDF!");
    try {
      const res = await checkDocument(pdf, rules);
      setResults(res.results || []);
    } catch (err) {
      console.error(err);
      alert("Error checking document. See console for details.");
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: 'Arial, sans-serif' }}>
      <h1>NIYAMR AI – PDF Checker</h1>

      <input
        type="file"
        accept="application/pdf"
        onChange={(e) => setPdf(e.target.files[0])}
      />

      <h3>Enter 3 Rules</h3>

      {rules.map((r, i) => (
        <input
          key={i}
          type="text"
          style={{ display: "block", margin: "10px 0", width: "400px" }}
          placeholder={`Rule ${i + 1}`}
          value={rules[i]}
          onChange={(e) => {
            const newRules = [...rules];
            newRules[i] = e.target.value;
            setRules(newRules);
          }}
        />
      ))}

      <button
        onClick={handleCheck}
        style={{ marginTop: "20px", padding: "10px 20px" }}
      >
        Check Document
      </button>

      <ResultTable results={results} />
    </div>
  );
}
