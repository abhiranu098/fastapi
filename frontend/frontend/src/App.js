import React, { useState } from "react";

function App() {

  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadFile = async () => {

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://127.0.0.1:8000/upload", {
      method: "POST",
      body: formData
    });

    alert("Document uploaded!");
  };

  const askQuestion = async () => {

    const response = await fetch("http://127.0.0.1:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        question: question
      })
    });

    const data = await response.json();

    setAnswer(data.answer);
  };

  return (

    <div style={{padding:"40px", fontFamily:"Arial"}}>

      <h2>📄 Document RAG Chatbot</h2>

      <h3>Upload Document</h3>

      <input
        type="file"
        onChange={(e)=>setFile(e.target.files[0])}
      />

      <button onClick={uploadFile}>
        Upload
      </button>

      <hr/>

      <h3>Ask Question</h3>

      <input
        style={{width:"400px"}}
        value={question}
        onChange={(e)=>setQuestion(e.target.value)}
        placeholder="Ask something about the document..."
      />

      <button onClick={askQuestion}>
        Ask
      </button>

      <h3>Answer</h3>

      <p>{answer}</p>

    </div>
  );
}

export default App;