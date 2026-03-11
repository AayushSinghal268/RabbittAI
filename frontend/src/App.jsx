import { useState } from 'react'
import axios from 'axios'
import './App.css'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [file, setFile] = useState(null)
  const [email, setEmail] = useState('')
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState(null)
  const [error, setError] = useState(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      const validTypes = ['text/csv', 'application/vnd.ms-excel', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet']
      if (!validTypes.includes(selectedFile.type) && !selectedFile.name.match(/\.(csv|xlsx|xls)$/i)) {
        setError('Please select a valid CSV or Excel file')
        setFile(null)
        return
      }
      if (selectedFile.size > 10 * 1024 * 1024) {
        setError('File size must be less than 10MB')
        setFile(null)
        return
      }
      setFile(selectedFile)
      setError(null)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!file) {
      setError('Please select a file')
      return
    }
    
    if (!email) {
      setError('Please enter an email address')
      return
    }

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    if (!emailRegex.test(email)) {
      setError('Please enter a valid email address')
      return
    }

    setLoading(true)
    setError(null)
    setMessage(null)

    const formData = new FormData()
    formData.append('file', file)
    formData.append('email', email)

    try {
      const response = await axios.post(`${API_URL}/api/analyze`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        timeout: 60000,
      })

      setMessage({
        type: 'success',
        text: response.data.message,
        preview: response.data.preview
      })
      
      setFile(null)
      setEmail('')
      e.target.reset()
      
    } catch (err) {
      console.error('Error:', err)
      const errorMessage = err.response?.data?.detail || err.message || 'An error occurred while processing your request'
      setError(errorMessage)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>📊 Sales Insight Automator</h1>
          <p>Upload your sales data and receive AI-powered insights via email</p>
        </header>

        <form onSubmit={handleSubmit} className="upload-form">
          <div className="form-group">
            <label htmlFor="file-upload" className="file-label">
              {file ? file.name : 'Choose CSV or Excel file'}
            </label>
            <input
              id="file-upload"
              type="file"
              accept=".csv,.xlsx,.xls"
              onChange={handleFileChange}
              disabled={loading}
              className="file-input"
            />
          </div>

          <div className="form-group">
            <input
              type="email"
              placeholder="Enter recipient email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              disabled={loading}
              className="email-input"
              required
            />
          </div>

          <button 
            type="submit" 
            disabled={loading || !file || !email}
            className="submit-button"
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Processing...
              </>
            ) : (
              'Analyze & Send'
            )}
          </button>
        </form>

        {error && (
          <div className="alert alert-error">
            <strong>Error:</strong> {error}
          </div>
        )}

        {message && (
          <div className="alert alert-success">
            <strong>Success!</strong> {message.text}
            {message.preview && (
              <details className="preview">
                <summary>Preview Summary</summary>
                <pre>{message.preview}</pre>
              </details>
            )}
          </div>
        )}

        <footer className="footer">
          <p>Supported formats: CSV, XLSX, XLS (max 10MB)</p>
          <a href={`${API_URL}/docs`} target="_blank" rel="noopener noreferrer">
            API Documentation
          </a>
        </footer>
      </div>
    </div>
  )
}

export default App
