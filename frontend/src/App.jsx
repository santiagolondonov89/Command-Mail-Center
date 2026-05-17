import React, { useState, useEffect } from 'react'
import Header from './components/Header'
import PendingEmailsPanel from './components/PendingEmailsPanel'
import PreviewPanel from './components/PreviewPanel'
import HistoryPanel from './components/HistoryPanel'
import './App.css'

function App() {
  const [selectedEmail, setSelectedEmail] = useState(null)
  const [pendingEmails, setPendingEmails] = useState([])
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchPendingEmails()
    fetchHistory()
  }, [])

  const fetchPendingEmails = async () => {
    try {
      const response = await fetch('/api/emails/pending')
      const data = await response.json()
      setPendingEmails(data)
      if (data.length > 0) {
        setSelectedEmail(data[0])
      }
    } catch (error) {
      console.error('Error fetching emails:', error)
    } finally {
      setLoading(false)
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await fetch('/api/history?days=15')
      const data = await response.json()
      setHistory(data)
    } catch (error) {
      console.error('Error fetching history:', error)
    }
  }

  const handleEmailSelect = (email) => {
    setSelectedEmail(email)
  }

  const handleEmailProcessed = (emailId, category) => {
    setPendingEmails(pendingEmails.filter(e => e.id !== emailId))
    setSelectedEmail(null)
    fetchHistory()

    if (pendingEmails.length > 1) {
      const remainingEmails = pendingEmails.filter(e => e.id !== emailId)
      setSelectedEmail(remainingEmails[0])
    }
  }

  return (
    <div className="app">
      <Header />
      <div className="main-layout">
        <PendingEmailsPanel
          emails={pendingEmails}
          selectedEmail={selectedEmail}
          onSelectEmail={handleEmailSelect}
          loading={loading}
        />
        <PreviewPanel
          email={selectedEmail}
          onEmailProcessed={handleEmailProcessed}
        />
        <HistoryPanel
          history={history}
        />
      </div>
    </div>
  )
}

export default App
