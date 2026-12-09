import React from 'react';
import { useState } from 'react';
import './App.css';

const API = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8001').replace(/\/$/, '');

async function apiRequest(url, options = {}) {
  let response;
  try {
    response = await fetch(url, options);
  } catch {
    throw new Error(`Cannot connect to the backend at ${API}. Make sure FastAPI is running and CORS is enabled.`);
  }
  const text = await response.text();
  let data = {};
  try { data = text ? JSON.parse(text) : {}; } catch { data = { detail: text }; }
  if (!response.ok) throw new Error(data.detail || data.message || `Request failed (${response.status})`);
  return data;
}

export default function App() {
  const [files, setFiles] = useState([]);
  const [docs, setDocs] = useState([]);
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState(null);
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState('');
  const [error, setError] = useState('');

  const chooseFiles = (event) => {
    setFiles(Array.from(event.target.files || []));
    setNotice(''); setError('');
  };

  async function uploadFiles() {
    if (!files.length || busy) return;
    setBusy(true); setError(''); setNotice('Uploading and processing your PDFs…');
    for (const file of files) {
      const id = `${file.name}-${file.size}-${file.lastModified}`;
      setDocs(old => [...old.filter(d => d.id !== id), { id, name: file.name, state: 'Uploading' }]);
      try {
        const form = new FormData();
        form.append('file', file);
        const uploaded = await apiRequest(`${API}/upload`, { method: 'POST', body: form });
        setDocs(old => old.map(d => d.id === id ? { ...d, state: 'Processing' } : d));
        const processed = await apiRequest(`${API}/process?filename=${encodeURIComponent(uploaded.saved_as)}`, { method: 'POST' });
        setDocs(old => old.map(d => d.id === id ? { ...d, state: 'Ready', savedAs: uploaded.saved_as, pages: processed.total_pages, chunks: processed.new_chunks } : d));
      } catch (e) {
        setDocs(old => old.map(d => d.id === id ? { ...d, state: 'Failed', reason: e.message } : d));
        setError(e.message);
      }
    }
    setFiles([]);
    setBusy(false);
    setNotice('Finished. Your PDFs are ready for questions when their status says Ready.');
  }

  async function ask(event) {
    event.preventDefault();
    if (!question.trim() || busy) return;
    if (!docs.some(d => d.state === 'Ready')) { setError('Upload and process a PDF first.'); return; }
    setBusy(true); setError(''); setAnswer({ question, loading: true });
    try {
      const data = await apiRequest(`${API}/ask?question=${encodeURIComponent(question.trim())}`, { method: 'POST' });
      setAnswer({ question, text: data.answer, sources: data.sources || [] });
    } catch (e) { setAnswer({ question, text: e.message, sources: [] }); }
    setBusy(false);
  }

  return <div className="app-shell">
    <header className="header"><div className="logo">folio<span>.</span></div><div className="header-caption">PDF QUESTION & ANSWER</div></header>
    <main className="main">
      <section className="intro"><h1>Ask your PDFs.</h1><p>Upload a document, let Folio read it, and ask a question.</p></section>

      <section className="card upload-card">
        <div className="section-title"><span className="number">1</span><div><h2>Upload PDFs</h2><p>Select one or more PDF files from your computer.</p></div></div>
        <label className="file-picker"><span className="file-plus">＋</span><span><strong>{files.length ? `${files.length} file(s) selected` : 'Choose PDF files'}</strong><small>{files.length ? files.map(f => f.name).join(', ') : 'PDF files only'}</small></span><input type="file" accept=".pdf,application/pdf" multiple onChange={chooseFiles} /></label>
        <button className="primary-btn" onClick={uploadFiles} disabled={!files.length || busy}>{busy ? 'Please wait…' : 'Upload & process'}</button>
        {docs.length > 0 && <div className="doc-list"><h3>Your documents</h3>{docs.map(doc => <div className="doc-row" key={doc.id}><span className="pdf-tag">PDF</span><div className="doc-info"><b>{doc.name}</b><small>{doc.pages ? `${doc.pages} pages · ${doc.chunks} chunks` : doc.reason || doc.state}</small></div><span className={`status ${doc.state.toLowerCase()}`}>{doc.state}</span></div>)}</div>}
      </section>

      <section className="card ask-card">
        <div className="section-title"><span className="number">2</span><div><h2>Ask a question</h2><p>Ask something about the PDFs you have processed.</p></div></div>
        <form onSubmit={ask}><textarea value={question} onChange={e => setQuestion(e.target.value)} placeholder="Example: What are the main concepts explained in this PDF?" rows="3" /><button className="primary-btn" type="submit" disabled={busy || !question.trim()}>{busy ? 'Finding answer…' : 'Submit question'}</button></form>
        {answer && <div className="answer"><h3>Answer</h3><div className="question-echo">{answer.question}</div>{answer.loading ? <p>Searching your PDFs…</p> : <><p className="answer-text">{answer.text}</p>{answer.sources?.length > 0 && <div className="source-list"><b>Sources</b>{answer.sources.map((s, i) => <div key={i}>{String(s.source || 'Document').replace(/^[a-f0-9]{32}_/i, '')} <span>Page {s.page ?? '—'}</span></div>)}</div>}</>}</div>}
      </section>

      {notice && <div className="notice">{notice}</div>}
      {error && <div className="error">{error}</div>}
      <p className="api-note">Backend: {API}</p>
    </main>
    <footer>FOLIO · SIMPLE PDF RESEARCH</footer>
  </div>;
}
