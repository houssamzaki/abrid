import { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Check, ChevronUp } from 'lucide-react'
import chatPreview from './assets/chat-preview.webp'
import mascot from './assets/mascot.png'
import appStoreBlack from './assets/app-store-black.svg'
import googlePlay from './assets/google-play.svg'
import downloadQr from './assets/download-new.svg'
import './styles.css'

const routes = { About: '/#about', Pricing: '/pricing', Download: '/download', 'Sign in': '/sign-in', 'Sign up': '/sign-up' }
const plans = [
  { name: 'Free', price: '$0', description: 'For exploring your personal knowledge.', features: ['Bring sources together', 'Ask questions about your sources'], action: 'Try for free' },
  { name: 'Pro', price: 'Coming soon', description: 'For individuals working with more knowledge.', features: ['Everything in Free', 'More room for your sources', 'Organize sources into collections', 'Save and revisit answers', 'Explore connections between sources'], action: 'Get in Touch' },
  { name: 'Team', price: 'Coming soon', description: 'For teams building a shared knowledge base.', features: ['Everything in Pro', 'Shared team workspace', 'Invite and manage members', 'Share collections and answers', 'Workspace access controls', 'Centralized team management'], action: 'Get in Touch' },
]
const pages = {
  '/projects': {
    title: 'Knowledge in action.', intro: 'Explore ways to bring scattered information into a useful workspace.',
    cards: [
      ['Research workspace', 'Gather papers and notes, compare findings, and trace answers back to their sources.'],
      ['Project handoff', 'Connect decisions, documents, and context so the next person can pick up the work.'],
      ['Knowledge library', 'Organize reference material around the questions you return to most often.'],
    ],
  },
  '/team': {
    title: 'Built for shared knowledge.', intro: 'Abrid helps teams make their collective knowledge easier to explore.',
    cards: [
      ['Shared context', 'Bring the sources behind team decisions into one place.'],
      ['Collaborative research', 'Give colleagues a common starting point for questions and discoveries.'],
      ['Workspace planning', 'Explore the proposed Team plan for shared collections and member access.'],
    ],
  },
  '/contact': {
    title: 'Get in touch.', intro: 'Find the right place to start with Abrid.',
    cards: [
      ['Plan questions', 'Compare the available and upcoming plans on the pricing page.'],
      ['Product questions', 'Visit the FAQs for an overview of sources, answers, and workspaces.'],
      ['Contact availability', 'Direct contact details are coming soon.'],
    ],
  },
}
const questions = [
  ['What is Abrid?', 'Abrid brings your sources together so you can ask questions and follow answers back to their context.'],
  ['How do answers connect to sources?', 'The goal is to make the supporting material easy to follow alongside each answer.'],
  ['Can I use Abrid with a team?', 'A shared Team workspace is planned. See Plans for the proposed features.'],
  ['Which plans are available?', 'Free is listed at $0. Pro and Team pricing is coming soon.'],
]

function Wordmark({ onClick }) {
  return <a className="wordmark" href="/#top" onClick={onClick}>Abrid<sup>®</sup></a>
}

function Pricing({ onFree }) {
  return (
    <section className="page-container" aria-labelledby="pricing-title">
      <div className="section-heading"><h1 id="pricing-title">Plans for your knowledge.</h1><p>Explore Abrid plans for individuals and teams.</p></div>
      <div className="plan-grid">{plans.map(plan => (
        <article className={`plan-card${plan.name === 'Pro' ? ' plan-featured' : ''}`} key={plan.name}>
          <div className="plan-summary">
            <div className="plan-title"><h2>{plan.name}</h2>{plan.name === 'Pro' && <span>Recommended</span>}</div>
            <p>{plan.description}</p><p className="plan-price">{plan.price}</p>
            {plan.action === 'Try for free'
              ? <button className="pill" onClick={onFree}>Try for free</button>
              : <a className="pill" href="/contact">Get in Touch</a>}
          </div>
          <div className="plan-features"><h3>Included features</h3><ul>{plan.features.map(feature => (
            <li key={feature}><span><Check size={14} aria-hidden="true" /></span>{feature}</li>
          ))}</ul></div>
        </article>
      ))}</div>
    </section>
  )
}

function InformationPage({ path }) {
  const page = pages[path]
  const isFaq = path === '/faqs'
  return (
    <section className="page-container">
      <div className="section-heading">
        <h1>{isFaq ? 'Frequently asked questions.' : page.title}</h1>
        <p>{isFaq ? 'Answers to the questions people ask about Abrid.' : page.intro}</p>
      </div>
      {isFaq ? <div className="faq-list">{questions.map(([question, answer]) => (
        <details key={question}><summary>{question}</summary><p>{answer}</p></details>
      ))}</div> : <div className="info-grid">{page.cards.map(([title, text], index) => (
        <article className="info-card" key={title}><span className="info-number">0{index + 1}</span><h2>{title}</h2><p>{text}</p></article>
      ))}</div>}
      <nav className="page-links" aria-label="Explore Abrid">
        <a className="pill" href="/pricing">Explore plans</a>
        <a className="secondary-button" href={isFaq ? '/contact' : '/faqs'}>{isFaq ? 'Get in Touch' : 'Read FAQs'}</a>
      </nav>
    </section>
  )
}

function AccessPage({ path, onFree }) {
  const signIn = path === '/sign-in'
  const title = signIn ? 'Sign in to Abrid.' : 'Create your Abrid account.'
  return (
    <section className="page-container">
      <div className="section-heading"><h1>{title}</h1>
        <p>Account access is coming soon. Explore the website while we prepare it.</p>
      </div>
      <div className="page-links">
        <button className="pill" onClick={onFree}>Explore the free preview</button>
        <a className="secondary-button" href="/download">Download options</a>
      </div>
    </section>
  )
}

function DownloadPage() {
  return (
    <section className="page-container">
      <div className="section-heading"><h1>Download Abrid.</h1><p>Scan the QR code for iOS or Android.</p></div>
      <div className="download-grid">
        <article className="download-card">
          <img className="download-qr" src={downloadQr} alt="QR code for the Abrid download" />
          <img className="store-badge" src={appStoreBlack} alt="Download on the App Store" />
        </article>
        <article className="download-card">
          <img className="download-qr" src={downloadQr} alt="QR code for the Abrid download" />
          <img className="store-badge google-badge" src={googlePlay} alt="Get it on Google Play" />
        </article>
      </div>
    </section>
  )
}

function HomeStory() {
  return <>
    <section className="home-section preview-section" id="about" aria-labelledby="preview-title">
      <div className="preview-intro"><span className="eyebrow">Product preview</span><h2 id="preview-title">Meet the workspace.</h2><p>See how the chat interface brings questions and source discovery together.</p></div>
      <figure className="product-preview">
        <div className="preview-window">
          <div className="preview-bar"><span className="preview-dots" aria-hidden="true"><i /><i /><i /></span><span>Abrid Chat</span></div>
          <div className="preview-crop"><img src={chatPreview} alt="Abrid chat preview with a question field and suggested prompts" loading="lazy" /></div>
        </div>
        <figcaption>Chat interface concept</figcaption>
      </figure>
    </section>
    <section className="home-section" aria-labelledby="guide-title">
      <div className="guide-card">
        <img className="guide-art" src={mascot} alt="Abrid's Moroccan legal mascot holding a law book" loading="lazy" />
        <div className="guide-copy"><span className="eyebrow">Abrid plans</span><h2 id="guide-title">Find your Abrid plan.</h2>
          <p>Explore plans for personal knowledge, individual research, and shared team workspaces.</p>
          <a className="pill" href="/pricing">Explore plans</a>
        </div>
      </div>
    </section>
  </>
}

function App() {
  const [panel, setPanel] = useState('Menu')
  const [menuOpen, setMenuOpen] = useState(false)
  const header = useRef(null)
  const dialog = useRef(null)
  const heading = useRef(null)
  const path = window.location.pathname.replace(/\/+$/, '') || '/'
  useEffect(() => {
    if (menuOpen) heading.current?.focus()
  }, [menuOpen, panel])
  useEffect(() => {
    const updateScroll = () => {
      const progress = window.matchMedia('(prefers-reduced-motion: reduce)').matches
        ? Number(window.scrollY > 12) : Math.min(1, Math.max(0, window.scrollY / 80))
      header.current?.style.setProperty('--glass', String(progress))
    }
    window.addEventListener('scroll', updateScroll, { passive: true })
    updateScroll()
    return () => window.removeEventListener('scroll', updateScroll)
  }, [])
  function showPanel(next) {
    setPanel(next)
    if (!dialog.current.open) dialog.current.showModal()
    setMenuOpen(true)
  }
  return (
    <div className="site" id="top">
      <svg className="glass-filters" aria-hidden="true" width="0" height="0">
        <filter id="glass-refraction" x="-10%" y="-30%" width="120%" height="160%" colorInterpolationFilters="sRGB">
          <feTurbulence type="fractalNoise" baseFrequency="0.012 0.025" numOctaves="2" seed="4" result="noise" />
          <feDisplacementMap in="SourceGraphic" in2="noise" scale="12" xChannelSelector="R" yChannelSelector="G" />
        </filter>
      </svg>
      <header className="site-header" ref={header}><div className="navbar">
        <Wordmark />
        <nav className="desktop-nav" aria-label="Main navigation">
          {Object.entries(routes).map(([label, url]) => <a key={url} className={label === 'Sign up' ? 'pill' : ''} href={url}>{label}</a>)}
        </nav>
        <button className="pill menu-button mobile-menu" type="button" aria-haspopup="dialog" aria-controls="site-menu" aria-expanded={menuOpen} onClick={() => showPanel('Menu')}>Menu <ChevronUp size={16} aria-hidden="true" /></button>
      </div></header>
      <main>
        {path === '/pricing' ? <Pricing onFree={() => showPanel('Try for free')} />
          : path === '/download' ? <DownloadPage />
          : ['/sign-in', '/sign-up'].includes(path) ? <AccessPage path={path} onFree={() => showPanel('Try for free')} />
          : pages[path] || path === '/faqs' ? <InformationPage path={path} />
          : <>
            <section className="hero" aria-labelledby="hero-title"><div className="hero-content">
              <h1 id="hero-title">Your knowledge, ready to work.</h1>
              <p className="hero-subtitle">Bring your sources together and turn scattered information into clear, useful answers.</p>
              <div className="hero-actions"><a className="pill" href="#about">Explore Abrid</a><button className="secondary-button" onClick={() => showPanel('Try for free')}>Try for free</button></div>
            </div></section>
            <HomeStory />
          </>}
      </main>
      <footer className="site-footer"><span>© {new Date().getFullYear()} Abrid</span>
        <nav aria-label="More Abrid"><a href="/projects">Projects</a><a href="/team">Team</a><a href="/faqs">FAQs</a><a href="/contact">Contact</a></nav>
      </footer>
      <dialog className="drawer" id="site-menu" ref={dialog} aria-labelledby="drawer-title" onClose={() => setMenuOpen(false)}>
        <header className="navbar"><Wordmark onClick={() => dialog.current.close()} /><button className="pill menu-button" onClick={() => dialog.current.close()}>Close <ChevronUp size={16} aria-hidden="true" /></button></header>
        <div className="drawer-content">
          <h2 id="drawer-title" className={panel === 'Menu' ? 'visually-hidden' : ''} tabIndex="-1" ref={heading}>{panel}</h2>
          {panel === 'Menu' ? <nav aria-label="Main navigation">{Object.entries(routes).map(([label, url]) => <a key={url} href={url}>{label}</a>)}</nav>
            : <><p>Abrid is ready when you are. Start exploring your knowledge for free.</p><button className="pill" onClick={() => showPanel('Menu')}>Back to menu</button></>}
        </div>
        <footer className="drawer-footer">© {new Date().getFullYear()} Abrid</footer>
      </dialog>
    </div>
  )
}

createRoot(document.getElementById('root')).render(<App />)
