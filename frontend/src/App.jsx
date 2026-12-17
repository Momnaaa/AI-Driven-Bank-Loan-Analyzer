
import { useState } from 'react'
import './App.css'

function BankLogo() {
  return (
    <div className="bank-logo">
      <svg viewBox="0 0 40 40" aria-hidden="true">
        <path d="M5 14 L20 5 L35 14" fill="none" stroke="white" strokeWidth="2" />
        <path d="M8 16 H32" stroke="#A89BFF" strokeWidth="2" />
        <path d="M11 17 V30 M20 17 V30 M29 17 V30" stroke="#2EC4B6" strokeWidth="3" />
        <path d="M7 32 H33" stroke="white" strokeWidth="2.5" />
      </svg>
    </div>
  )
}

function App() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [remember, setRemember] = useState(false)
  const [showPassword, setShowPassword] = useState(false)
  const [errors, setErrors] = useState({})
  const [loggedIn, setLoggedIn] = useState(
    localStorage.getItem('staffLoggedIn') === 'true'
  )

  function handleLogin(e) {
    e.preventDefault()

    const newErrors = {}

    if (!email.trim()) {
      newErrors.email = 'Email address is required'
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      newErrors.email = 'Please enter a valid email address'
    }

    if (!password.trim()) {
      newErrors.password = 'Password is required'
    }

    setErrors(newErrors)

    if (Object.keys(newErrors).length === 0) {
      setLoggedIn(true)

      if (remember) {
        localStorage.setItem('staffLoggedIn', 'true')
      } else {
        sessionStorage.setItem('staffLoggedIn', 'true')
      }
    }
  }

  function handleLogout() {
    localStorage.removeItem('staffLoggedIn')
    sessionStorage.removeItem('staffLoggedIn')
    setLoggedIn(false)
    setEmail('')
    setPassword('')
    setRemember(false)
    setErrors({})
  }

  if (loggedIn) {
    return (
      <div className="dashboard">
        <header className="dashboard-header">
          <div className="dashboard-brand">
            <BankLogo />
            <span>AI-Driven Bank Loan Analyzer</span>
          </div>
          <button className="logout-button" onClick={handleLogout}>
            Logout
          </button>
        </header>

        <main className="dashboard-content">
          <h1>Staff Dashboard</h1>
          <p>Welcome to your loan assessment workspace.</p>
        </main>
      </div>
    )
  }

  return (
    <main className="login-page">
      <section className="left-panel">
        <div className="brand">
          <BankLogo />
          <h2>AI-Driven Bank<br />Loan Analyzer</h2>
        </div>

        <div className="teal-line" />

        <p className="portal-label">STAFF ACCESS PORTAL</p>

        <div className="welcome-section">
          <h1>Welcome to your loan<br />assessment workspace.</h1>
          <p>
            A centralized platform to review applications, verify documents,
            and support consistent loan assessment.
          </p>
        </div>

        <div className="left-footer">
          <div className="purple-line" />
          <p>Intelligent Assessment. Informed Decisions.</p>
        </div>
      </section>

      <section className="right-panel">
        <div className="login-card">
          <BankLogo />

          <h1>Welcome Back</h1>
          <p className="card-subtitle">Sign in to access your staff account</p>

          <form onSubmit={handleLogin} noValidate>
            <div className="form-group">
              <label htmlFor="email">Email Address</label>
              <input
                id="email"
                type="email"
                placeholder="Enter your email address"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
              {errors.email && <p className="error-message">{errors.email}</p>}
            </div>

            <div className="form-group">
              <label htmlFor="password">Password</label>
              <div className="password-wrapper">
                <input
                  id="password"
                  type={showPassword ? 'text' : 'password'}
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                />
                <button
                  type="button"
                  className="eye-button"
                  onClick={() => setShowPassword(!showPassword)}
                  aria-label={showPassword ? 'Hide password' : 'Show password'}
                >
                  {showPassword ? 'Hide' : 'Show'}
                </button>
              </div>
              {errors.password && (
                <p className="error-message">{errors.password}</p>
              )}
            </div>

            <label className="remember-label">
              <input
                type="checkbox"
                checked={remember}
                onChange={(e) => setRemember(e.target.checked)}
              />
              Remember me
            </label>

            <button type="submit" className="login-button">
              Login <span>→</span>
            </button>
          </form>

          <div className="card-divider" />

          <p className="authorized">
            <span>✓</span> Authorized staff access only
          </p>
        </div>

        <footer className="right-footer">
          © 2026 AI-Driven Bank Loan Analyzer. All rights reserved.
        </footer>
      </section>
    </main>
  )
}

export default App
