import { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { ChevronUp } from 'lucide-react'
import './styles.css'

const menuItems = ['Projects', 'Plans', 'Team', 'FAQs', 'Get in Touch']
const panelCopy = {
  Projects: 'A clear home for your sources, notes, and the ideas that connect them.',
  Plans: 'Bring your knowledge together and make it ready to use. Plan details are coming soon.',
  Team: 'Team profiles are pending.',
  FAQs: 'Abrid helps you collect, connect, and understand the knowledge you already have.',
  'Get in Touch': 'Contact details are pending.',
  'Try for free': 'Abrid is ready when you are. Start exploring your knowledge for free.',
}

function Wordmark({ onClick }) {
  return <a className="wordmark" href="#top" onClick={onClick}>Abrid<sup>®</sup></a>
}

function App() {
  const [panel, setPanel] = useState('Menu')
  const [menuOpen, setMenuOpen] = useState(false)
  const dialog = useRef(null)
  const heading = useRef(null)
  const isMenu = panel === 'Menu'

  useEffect(() => {
    if (menuOpen) heading.current?.focus()
  }, [menuOpen, panel])

  function showPanel(nextPanel) {
    setPanel(nextPanel)
    if (!dialog.current.open) dialog.current.showModal()
    setMenuOpen(true)
  }

  return (
    <div className="site" id="top">
      <header className="site-header">
        <div className="navbar">
          <Wordmark />
          <button className="pill menu-button" type="button" aria-haspopup="dialog" aria-controls="site-menu" aria-expanded={menuOpen} onClick={() => showPanel('Menu')}>
            Menu <ChevronUp size={16} aria-hidden="true" />
          </button>
        </div>
      </header>

      <main>
        <section className="hero" aria-labelledby="hero-title">
          <div className="hero-blur" aria-hidden="true" />
          <div className="hero-content">
            <h1 id="hero-title">
              Your knowledge, ready to work.
            </h1>
            <p className="hero-subtitle">
              Bring your sources together and turn scattered information into clear, useful answers.
            </p>
            <div className="hero-actions">
              <a className="pill plans-button" href="#how-it-works">See how it works</a>
              <button className="book-button" type="button" aria-haspopup="dialog" onClick={() => showPanel('Try for free')}>Try for free</button>
            </div>
          </div>
        </section>

        <section id="how-it-works" aria-label="How Abrid works">
          <ol className="story">
            <li className="scene">
              <div>
                <h2>Understand</h2>
                <p>Ask a question and follow every answer back to the knowledge behind it.</p>
              </div>
            </li>
          </ol>
        </section>
      </main>

      <dialog className="drawer" id="site-menu" ref={dialog} aria-labelledby="drawer-title" onClose={() => setMenuOpen(false)}>
        <header className="navbar">
          <Wordmark onClick={() => dialog.current.close()} />
          <button className="pill menu-button close-button" type="button" onClick={() => dialog.current.close()}>
            Close <ChevronUp size={16} aria-hidden="true" />
          </button>
        </header>
        <div className="drawer-content">
          <h2 id="drawer-title" className={isMenu ? 'visually-hidden' : ''} tabIndex="-1" ref={heading}>{panel}</h2>
          {isMenu ? (
            <nav aria-label="Main navigation">
              {menuItems.map(item => <button key={item} type="button" onClick={() => showPanel(item)}>{item}</button>)}
            </nav>
          ) : (
            <>
              <p>{panelCopy[panel]}</p>
              <button className="pill" type="button" onClick={() => showPanel('Menu')}>Back to menu</button>
            </>
          )}
        </div>
        <footer className="drawer-footer">© {new Date().getFullYear()} Abrid</footer>
      </dialog>
    </div>
  )
}

createRoot(document.getElementById('root')).render(<App />)
