import React, { useState, useEffect } from 'react'
import './ConfigModal.css'

function ConfigModal({ onClose }) {
  const [rules, setRules] = useState([])
  const [newRule, setNewRule] = useState({
    name: '',
    category: 'whatsapp',
    condition_type: 'keyword',
    condition_value: '',
  })
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchRules()
  }, [])

  const fetchRules = async () => {
    try {
      const response = await fetch('/api/rules')
      const data = await response.json()
      setRules(data)
    } catch (err) {
      setError('Failed to fetch rules')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleAddRule = async () => {
    if (!newRule.name || !newRule.condition_value) {
      setError('Please fill in all fields')
      return
    }

    try {
      const response = await fetch('/api/rules', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newRule),
      })

      if (response.ok) {
        const addedRule = await response.json()
        setRules([...rules, addedRule])
        setNewRule({
          name: '',
          category: 'whatsapp',
          condition_type: 'keyword',
          condition_value: '',
        })
        setError(null)
      }
    } catch (err) {
      setError('Failed to add rule')
      console.error(err)
    }
  }

  const handleDeleteRule = async (ruleId) => {
    try {
      const response = await fetch(`/api/rules/${ruleId}`, {
        method: 'DELETE',
      })

      if (response.ok) {
        setRules(rules.filter(r => r.id !== ruleId))
      }
    } catch (err) {
      setError('Failed to delete rule')
      console.error(err)
    }
  }

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2>Configure Categorization Rules</h2>
          <button className="close-button" onClick={onClose}>×</button>
        </div>

        <div className="modal-body">
          {error && <div className="error-message">{error}</div>}

          <div className="new-rule-section">
            <h3>Add New Rule</h3>
            <div className="form-group">
              <label>Rule Name</label>
              <input
                type="text"
                value={newRule.name}
                onChange={(e) => setNewRule({ ...newRule, name: e.target.value })}
                placeholder="e.g., Invoice from Supplier"
              />
            </div>

            <div className="form-row">
              <div className="form-group">
                <label>Condition Type</label>
                <select
                  value={newRule.condition_type}
                  onChange={(e) => setNewRule({ ...newRule, condition_type: e.target.value })}
                >
                  <option value="keyword">Keyword</option>
                  <option value="sender">Sender Email</option>
                </select>
              </div>

              <div className="form-group">
                <label>Condition Value</label>
                <input
                  type="text"
                  value={newRule.condition_value}
                  onChange={(e) => setNewRule({ ...newRule, condition_value: e.target.value })}
                  placeholder={newRule.condition_type === 'keyword' ? 'e.g., invoice' : 'e.g., supplier@example.com'}
                />
              </div>
            </div>

            <div className="form-group">
              <label>Auto-Category To</label>
              <select
                value={newRule.category}
                onChange={(e) => setNewRule({ ...newRule, category: e.target.value })}
              >
                <option value="whatsapp">Send to WhatsApp 💬</option>
                <option value="excel">Update Excel 📊</option>
                <option value="unknown">Don't Know ❓</option>
              </select>
            </div>

            <button className="add-button" onClick={handleAddRule}>+ Add Rule</button>
          </div>

          <div className="existing-rules-section">
            <h3>Existing Rules ({rules.length})</h3>
            {loading ? (
              <p>Loading rules...</p>
            ) : rules.length === 0 ? (
              <p className="no-rules">No rules configured yet</p>
            ) : (
              <div className="rules-list">
                {rules.map((rule) => (
                  <div key={rule.id} className="rule-row">
                    <div className="rule-info">
                      <div className="rule-name">{rule.name}</div>
                      <div className="rule-condition">
                        {rule.condition_type === 'keyword' ? '🔍' : '📧'} {rule.condition_value}
                      </div>
                    </div>
                    <div className="rule-category">{rule.category}</div>
                    <button
                      className="delete-button"
                      onClick={() => handleDeleteRule(rule.id)}
                    >
                      🗑️
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="modal-footer">
          <button className="close-modal-button" onClick={onClose}>Close</button>
        </div>
      </div>
    </div>
  )
}

export default ConfigModal
