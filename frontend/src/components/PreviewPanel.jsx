import React, { useState } from 'react'
import CategoryButton from './CategoryButton'
import './PreviewPanel.css'

function PreviewPanel({ email, onEmailProcessed }) {
  const [processingCategory, setProcessingCategory] = useState(null)

  if (!email) {
    return (
      <div className="panel preview-panel">
        <div className="no-email-selected">
          <p>Select an email to preview</p>
        </div>
      </div>
    )
  }

  const handleCategorySelect = async (category) => {
    setProcessingCategory(category)
    try {
      const response = await fetch(`/api/emails/${email.id}/categorize`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ category }),
      })

      if (response.ok) {
        onEmailProcessed(email.id, category)
      }
    } catch (error) {
      console.error('Error categorizing email:', error)
    } finally {
      setProcessingCategory(null)
    }
  }

  return (
    <div className="panel preview-panel">
      <div className="preview-header">
        <div className="preview-subject">{email.subject}</div>
        <div className="preview-meta">
          <span className="preview-from">From: {email.from_address}</span>
          <span className="preview-date">
            {new Date(email.received_date).toLocaleString()}
          </span>
        </div>
      </div>

      <div className="preview-body">
        <p>{email.body}</p>
      </div>

      {email.attachments && email.attachments.length > 0 && (
        <div className="attachments">
          <h4>Attachments</h4>
          <ul>
            {email.attachments.map((att, idx) => (
              <li key={idx}>
                📎 {att.filename}
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="action-buttons">
        <CategoryButton
          label="Send to WhatsApp"
          category="whatsapp"
          emoji="💬"
          onClick={() => handleCategorySelect('whatsapp')}
          disabled={processingCategory !== null}
          loading={processingCategory === 'whatsapp'}
        />
        <CategoryButton
          label="Update Excel"
          category="excel"
          emoji="📊"
          onClick={() => handleCategorySelect('excel')}
          disabled={processingCategory !== null}
          loading={processingCategory === 'excel'}
        />
        <CategoryButton
          label="Don't Know"
          category="unknown"
          emoji="❓"
          onClick={() => handleCategorySelect('unknown')}
          disabled={processingCategory !== null}
          loading={processingCategory === 'unknown'}
        />
      </div>
    </div>
  )
}

export default PreviewPanel
