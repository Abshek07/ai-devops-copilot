import React, { useState } from "react";
import axios from "axios";

function App() {

  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState("");

  // Upload logs
  const uploadFile = async () => {

    const formData = new FormData();
    formData.append("file", file);

    await axios.post(
      "http://127.0.0.1:8000/upload-log/",
      formData
    );

    alert("Logs uploaded successfully!");
  };

  // Ask AI question
  const askQuestion = async () => {

    const res = await axios.get(
      "http://127.0.0.1:8000/ask/",
      {
        params: {
          query: question
        }
      }
    );

    setResponse(res.data.response);
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>

      <h1>🚀 AI DevOps Copilot</h1>

      <h3>Upload CI/CD Logs</h3>

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={uploadFile}>
        Upload Logs
      </button>

      <hr />

      <h3>Ask AI</h3>

      <input
        type="text"
        placeholder="Why did build fail?"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        style={{ width: "400px", padding: "10px" }}
      />

      <button onClick={askQuestion}>
        Ask
      </button>

      <hr />

      <h3>AI Response</h3>

      <div
        style={{
          background: "#f4f4f4",
          padding: "20px",
          borderRadius: "10px"
        }}
      >
        {response}
      </div>

    </div>
  );
}

export default App;