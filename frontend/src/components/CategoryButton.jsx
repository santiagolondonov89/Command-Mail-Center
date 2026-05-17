import React from 'react'
import './CategoryButton.css'

function CategoryButton({ label, category, emoji, onClick, disabled, loading }) {
  return (
    <button
      className={`category-button category-${category} ${loading ? 'loading' : ''}`}
      onClick={onClick}
      disabled={disabled}
      title={label}
    >
      <span className="button-emoji">{emoji}</span>
      <span className="button-label">{label}</span>
      {loading && <span className="spinner"></span>}
    </button>
  )
}

export default CategoryButton
