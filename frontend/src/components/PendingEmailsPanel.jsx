import React from 'react'
import './PendingEmailsPanel.css'

function PendingEmailsPanel({ emails, selectedEmail, onSelectEmail, loading }) {
  if (loading) {
    return (
      <div className="panel pending-panel">
        <h2>Pending Emails</h2>
        <p className="loading">Loading emails...</p>
      </div>
    )
  }

  if (emails.length === 0) {
    return (
      <div className="panel pending-panel">
        <h2>Pending Emails</h2>
        <p className="empty-state">✓ All emails processed!</p>
      </div>
    )
  }

  return (
    <div className="panel pending-panel">
      <h2>Pending Emails ({emails.length})</h2>
      <div className="email-list">
        {emails.map((email) => (
          <div
            key={email.id}
            className={`email-item ${selectedEmail?.id === email.id ? 'selected' : ''}`}
            onClick={() => onSelectEmail(email)}
          >
            <div className="email-from">{email.from_address}</div>
            <div className="email-subject">{email.subject}</div>
            <div className="email-date">
              {new Date(email.received_date).toLocaleDateString()}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default PendingEmailsPanel
