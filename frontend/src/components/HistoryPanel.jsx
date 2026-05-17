import React from 'react'
import './HistoryPanel.css'

function HistoryPanel({ history }) {
  const getCategoryColor = (category) => {
    switch (category) {
      case 'whatsapp':
        return '#25d366'
      case 'excel':
        return '#2d7c3f'
      case 'unknown':
        return '#f59e0b'
      default:
        return '#999'
    }
  }

  const getCategoryEmoji = (category) => {
    switch (category) {
      case 'whatsapp':
        return '💬'
      case 'excel':
        return '📊'
      case 'unknown':
        return '❓'
      default:
        return '✓'
    }
  }

  return (
    <div className="panel history-panel">
      <h2>History (Last 15 days)</h2>
      {history.length === 0 ? (
        <p className="empty-state">No processed emails yet</p>
      ) : (
        <div className="history-list">
          {history.map((item) => (
            <div key={item.id} className="history-item">
              <div className="history-badge" style={{ backgroundColor: getCategoryColor(item.category) }}>
                {getCategoryEmoji(item.category)}
              </div>
              <div className="history-content">
                <div className="history-subject">{item.email_subject}</div>
                <div className="history-from">{item.email_from}</div>
                <div className="history-date">
                  {new Date(item.processed_date).toLocaleDateString()} {new Date(item.processed_date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default HistoryPanel
