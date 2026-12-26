
import { useState } from 'react'
import './App.css'

function App() {
  const [prompt, setPrompt] = useState('')
  const [messages, setMessages] = useState([])
  const [isLoading, setIsLoading] = useState(false)

  const handleSend = async (e) => {
    e.preventDefault()

    if (!prompt.trim() || isLoading) return

    const userMessage = prompt.trim()

    setMessages((previous) => [
      ...previous,
      { role: 'user', content: userMessage }
    ])

    setPrompt('')
    setIsLoading(true)

    try {
      const apiResponse = await fetch(
        'http://127.0.0.1:8000/api/v1/chat',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            prompt: userMessage
          })
        }
      )

      if (!apiResponse.ok) {
        throw new Error(`API error: ${apiResponse.status}`)
      }

      const data = await apiResponse.json()

      setMessages((previous) => [
        ...previous,
        {
          role: 'assistant',
          content: data.response,
          provider: data.provider,
          fallback: data.fallback_used
        }
      ])

    } catch (error) {
      console.error('Gateway error:', error)

      setMessages((previous) => [
        ...previous,
        {
          role: 'assistant',
          content: 'Unable to connect to LLM Gateway. Please try again.'
        }
      ])
    } finally {
      setIsLoading(false)
    }
  }

  const handleNewChat = () => {
    setMessages([])
    setPrompt('')
  }

  return (
    <div className="app-container">

      <aside className="sidebar">
        <h2>⚡ LLM Gateway</h2>

        <button className="new-chat" onClick={handleNewChat}>
          + New Chat
        </button>

        <div className="sidebar-info">
          <p>SMART FALLBACKS</p>
          <span>OpenAI → Gemini</span>
        </div>

        <div className="sidebar-footer">
          <span>Python + FastAPI</span>
          <span>React Frontend</span>
        </div>
      </aside>

      <main className="chat-area">

        <header className="topbar">
          <h3>LLM Gateway with Smart Fallbacks</h3>
          <span className="status">● Gateway UI</span>
        </header>

        <section className="chat-content">

          {messages.length === 0 ? (
            <div className="welcome">
              <div className="welcome-icon">⚡</div>
              <h1>Welcome to LLM Gateway</h1>
              <p>
                Ask a question and experience intelligent
                LLM provider integration.
              </p>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <div
                  className={`message ${message.role}`}
                  key={index}
                >
                  <strong>
                    {message.role === 'user' ? 'You' : 'AI'}
                  </strong>

                  <p>{message.content}</p>

                  {message.role === 'assistant' && message.provider && (
                    <small>
                      Provider: {message.provider}
                      {message.fallback && ' | Fallback used'}
                    </small>
                  )}
                </div>
              ))}

              {isLoading && (
                <div className="message assistant">
                  <strong>AI</strong>
                  <p>Generating response...</p>
                </div>
              )}
            </div>
          )}

        </section>

        <form className="input-area" onSubmit={handleSend}>
          <input
            type="text"
            placeholder="Ask anything..."
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            disabled={isLoading}
          />

          <button type="submit" disabled={isLoading || !prompt.trim()}>
            {isLoading ? 'Sending...' : 'Send ↑'}
          </button>
        </form>

        <p className="footer-note">
          LLM Gateway • OpenAI Primary • Gemini Fallback
        </p>

      </main>
    </div>
  )
}

export default App
