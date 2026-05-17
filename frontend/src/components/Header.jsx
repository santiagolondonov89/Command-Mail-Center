import React, { useState } from 'react'
import ConfigModal from './ConfigModal'
import './Header.css'

function Header() {
  const [showConfigModal, setShowConfigModal] = useState(false)

  return (
    <>
      <header className="header">
        <div className="header-left">
          <h1 className="title">
            <span className="command">Command</span>
            <span className="mail-center">Mail Center</span>
          </h1>
        </div>
        <div className="header-right">
          <button
            className="config-button"
            onClick={() => setShowConfigModal(true)}
          >
            ⚙️ Configure Rules
          </button>
        </div>
      </header>
      {showConfigModal && (
        <ConfigModal onClose={() => setShowConfigModal(false)} />
      )}
    </>
  )
}

export default Header
