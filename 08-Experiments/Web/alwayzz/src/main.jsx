import { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { ArrowRight, Check, ChevronUp, Globe, Scale } from 'lucide-react'
import chatPreview from './assets/chat-preview.webp'
import mascot from './assets/mascot.png'
import { BrandSymbol } from './components/BrandMark'
import { LegalDemo } from './components/LegalDemo'
import { COPY } from './content'
import './styles.css'

function normalizePath(pathname) {
  const clean = pathname.replace(/\/+$/, '') || '/'
  return clean === '/index.html' ? '/' : clean
}

function Wordmark({ onNavigate }) {
  return (
    <a
      className="wordmark"
      href="/"
      aria-label="ABRID"
      onClick={event => {
        event.preventDefault()
        onNavigate('/')
      }}
    >
      <BrandSymbol size={28} className="wordmark-symbol" />
      <span className="wordmark-text">
        Abrid<sup>®</sup>
      </span>
    </a>
  )
}

function Pricing({ copy, onNavigate }) {
  return (
    <section className="page-container pricing" aria-labelledby="pricing-title">
      <div className="section-heading">
        <h1 id="pricing-title">{copy.title}</h1>
        <p>{copy.subtitle}</p>
      </div>
      <div className="plan-grid">
        {copy.plans.map(plan => (
          <article className={`plan-card${plan.featured ? ' plan-featured' : ''}`} key={plan.name}>
            <div className="plan-summary">
              <div className="plan-title">
                <h2>{plan.name}</h2>
                {plan.featured && <span>{copy.badge}</span>}
              </div>
              <p>{plan.description}</p>
              <p className="plan-price">{plan.price}</p>
              <button className="pill" type="button" onClick={() => onNavigate(plan.route)}>
                {plan.action}
              </button>
            </div>
            <div className="plan-features">
              <h3>
                {copy.featuresLabel
                  ? plan.featured
                    ? copy.featuredFeaturesLabel
                    : copy.featuresLabel
                  : plan.featured
                    ? 'Points clés'
                    : 'Inclus'}
              </h3>
              <ul>
                {plan.features.map(feature => (
                  <li key={feature}>
                    <span>
                      <Check size={14} aria-hidden="true" />
                    </span>
                    {feature}
                  </li>
                ))}
              </ul>
            </div>
          </article>
        ))}
      </div>
    </section>
  )
}

function InformationPage({ path, copy, onNavigate }) {
  const isFaq = path === '/faqs'
  const page = isFaq ? copy.faqs : copy.pages[path] || copy.pages['/sources']
  const isFr = copy.langName === 'FR'

  return (
    <section className="page-container information-page">
      <div className="section-heading">
        <h1>{page.title}</h1>
        <p>{page.intro}</p>
      </div>

      {isFaq ? (
        <div className="faq-list">
          {page.items.map(([question, answer]) => (
            <details key={question}>
              <summary>{question}</summary>
              <p>{answer}</p>
            </details>
          ))}
        </div>
      ) : (
        <div className="info-grid">
          {page.cards.map(([title, description], index) => (
            <article className="info-card" key={title}>
              <span className="info-number">0{index + 1}</span>
              <h2>{title}</h2>
              <p>{description}</p>
            </article>
          ))}
        </div>
      )}

      <nav className="page-links" aria-label={copy.footer.linksLabel}>
        <a
          className="pill"
          href="/demo"
          onClick={event => {
            event.preventDefault()
            onNavigate('/demo')
          }}
        >
          {isFr ? 'Tester la démo SMS' : 'Try the SMS demo'}
        </a>
        <a
          className="secondary-button"
          href={isFaq ? '/sources' : '/faqs'}
          onClick={event => {
            event.preventDefault()
            onNavigate(isFaq ? '/sources' : '/faqs')
          }}
        >
          {isFaq ? (isFr ? 'Sources & Méthode' : 'Sources & Method') : isFr ? 'Lire la FAQ' : 'Read FAQs'}
        </a>
      </nav>
    </section>
  )
}

function HomeStory({ copy, onNavigate }) {
  return (
    <>
      <section className="home-section" id="how-it-works" aria-labelledby="how-title">
        <div className="section-heading">
          <h2 id="how-title">{copy.steps.title}</h2>
          <p>{copy.steps.subtitle}</p>
        </div>
        <div className="home-steps">
          {copy.steps.items.map((step, index) => (
            <article className="home-step" key={step.title}>
              <span className="info-number">0{index + 1}</span>
              <h3>{step.title}</h3>
              <p>{step.text}</p>
            </article>
          ))}
        </div>
      </section>

      <LegalDemo copy={copy.demo} />

      <section className="home-section preview-section" aria-labelledby="preview-title">
        <div className="preview-intro">
          <span className="eyebrow">{copy.preview.label}</span>
          <h2 id="preview-title">{copy.preview.title}</h2>
          <p>{copy.preview.subtitle}</p>
        </div>
        <figure className="product-preview">
          <div className="preview-window">
            <div className="preview-bar">
              <span className="preview-dots" aria-hidden="true">
                <i />
                <i />
                <i />
              </span>
              <span>{copy.langName === 'FR' ? 'ABRID · Loi 09-08' : 'ABRID · Law 09-08'}</span>
            </div>
            <div className="preview-crop">
              <img src={chatPreview} alt={copy.preview.alt} loading="lazy" />
            </div>
          </div>
          <figcaption>{copy.preview.caption}</figcaption>
        </figure>
      </section>

      <section className="home-section" aria-labelledby="guide-title">
        <div className="guide-card">
          <img className="guide-art" src={mascot} alt={copy.guide.alt} loading="lazy" />
          <div className="guide-copy">
            <span className="eyebrow">{copy.guide.label}</span>
            <h2 id="guide-title">{copy.guide.title}</h2>
            <p>{copy.guide.text}</p>
            <a
              className="pill"
              href="/sources"
              onClick={event => {
                event.preventDefault()
                onNavigate('/sources')
              }}
            >
              {copy.guide.cta}
              <ArrowRight size={16} aria-hidden="true" />
            </a>
          </div>
        </div>
      </section>
    </>
  )
}

function App() {
  const [lang, setLang] = useState('fr')
  const [path, setPath] = useState(() => normalizePath(window.location.pathname))
  const [menuOpen, setMenuOpen] = useState(false)
  const header = useRef(null)
  const dialog = useRef(null)
  const heading = useRef(null)

  const copy = COPY[lang]

  useEffect(() => {
    document.documentElement.lang = lang
    document.title =
      lang === 'fr'
        ? 'ABRID — Le droit marocain, clair et sourcé'
        : 'ABRID — Moroccan law, clear and cited'
  }, [lang])

  useEffect(() => {
    const onPopState = () => setPath(normalizePath(window.location.pathname))
    window.addEventListener('popstate', onPopState)
    return () => window.removeEventListener('popstate', onPopState)
  }, [])

  useEffect(() => {
    if (menuOpen) heading.current?.focus()
  }, [menuOpen])

  useEffect(() => {
    const updateScroll = () => {
      const progress = window.matchMedia('(prefers-reduced-motion: reduce)').matches
        ? Number(window.scrollY > 12)
        : Math.min(1, Math.max(0, window.scrollY / 80))
      header.current?.style.setProperty('--glass', String(progress))
    }
    window.addEventListener('scroll', updateScroll, { passive: true })
    updateScroll()
    return () => window.removeEventListener('scroll', updateScroll)
  }, [])

  function navigate(nextPath) {
    const target = normalizePath(nextPath)
    if (dialog.current?.open) dialog.current.close()
    if (target !== path) {
      window.history.pushState({}, '', target)
      setPath(target)
    }
    window.scrollTo({ top: 0, behavior: 'auto' })
  }

  function openMenu() {
    if (!dialog.current?.open) dialog.current?.showModal()
    setMenuOpen(true)
  }

  const toggleLanguage = () => setLang(prev => (prev === 'fr' ? 'en' : 'fr'))

  const renderMain = () => {
    if (path === '/pricing') return <Pricing copy={copy.pricing} onNavigate={navigate} />
    if (path === '/demo') return <LegalDemo copy={copy.demo} standalone />
    if (path === '/sources' || path === '/contact' || path === '/faqs') {
      return <InformationPage path={path} copy={copy} onNavigate={navigate} />
    }

    return (
      <>
        <section className="hero" aria-labelledby="hero-title">
          <div className="hero-content">
            <span className="eyebrow">{copy.hero.eyebrow}</span>
            <h1 id="hero-title">{copy.hero.title}</h1>
            <p className="hero-subtitle">{copy.hero.subtitle}</p>
            <div className="hero-actions">
              <a
                className="pill primary-cta"
                href="#legal-demo"
                onClick={event => {
                  event.preventDefault()
                  document.getElementById('legal-demo')?.scrollIntoView({
                    behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth',
                  })
                }}
              >
                {copy.hero.primaryCta}
                <ArrowRight size={16} aria-hidden="true" />
              </a>
              <a className="secondary-button" href="#how-it-works">
                {copy.hero.secondaryCta}
              </a>
            </div>
            <p className="hero-disclaimer">
              <Scale size={14} aria-hidden="true" />
              <span>{copy.hero.disclaimer}</span>
            </p>
          </div>
        </section>

        <HomeStory copy={copy} onNavigate={navigate} />
      </>
    )
  }

  return (
    <div className="site" id="top">
      <a className="skip-link" href="#main-content">
        {copy.skipToContent}
      </a>

      <header className="site-header" ref={header}>
        <div className="navbar">
          <Wordmark onNavigate={navigate} />
          <div className="navbar-actions">
            <button
              className="lang-button"
              type="button"
              onClick={toggleLanguage}
              aria-label={copy.switchLangLabel}
            >
              <Globe size={15} aria-hidden="true" />
              <span>{lang === 'fr' ? 'EN' : 'FR'}</span>
            </button>
            <button
              className="pill menu-button"
              type="button"
              aria-haspopup="dialog"
              aria-controls="site-menu"
              aria-expanded={menuOpen}
              onClick={openMenu}
            >
              {copy.nav.menu} <ChevronUp size={16} aria-hidden="true" />
            </button>
          </div>
        </div>
      </header>

      <main id="main-content">{renderMain()}</main>

      <footer className="site-footer">
        <div className="footer-inner">
          <div className="footer-brand">
            <Wordmark onNavigate={navigate} />
            <p>{copy.footer.mission}</p>
          </div>
          <nav className="footer-nav" aria-label={copy.footer.linksLabel}>
            {copy.nav.items.map(item => (
              <a
                key={item.path}
                href={item.path}
                onClick={event => {
                  event.preventDefault()
                  navigate(item.path)
                }}
              >
                {item.label}
              </a>
            ))}
          </nav>
        </div>
        <div className="footer-bottom">
          <span>© {new Date().getFullYear()} {copy.footer.copyright}</span>
        </div>
      </footer>

      <dialog
        className="drawer"
        id="site-menu"
        ref={dialog}
        aria-labelledby="drawer-title"
        onClose={() => setMenuOpen(false)}
      >
        <header className="navbar">
          <Wordmark onNavigate={navigate} />
          <button
            className="pill menu-button close-button"
            type="button"
            onClick={() => dialog.current?.close()}
          >
            {copy.nav.close} <ChevronUp size={16} aria-hidden="true" />
          </button>
        </header>
        <div className="drawer-content">
          <h2 id="drawer-title" className="visually-hidden" tabIndex="-1" ref={heading}>
            {copy.nav.menu}
          </h2>
          <nav aria-label={copy.nav.menu}>
            {copy.nav.items.map(item => (
              <a
                key={item.path}
                href={item.path}
                className={path === item.path ? 'is-current' : ''}
                onClick={event => {
                  event.preventDefault()
                  navigate(item.path)
                }}
              >
                {item.label}
              </a>
            ))}
          </nav>
        </div>
        <footer className="drawer-footer">{copy.footer.mission}</footer>
      </dialog>
    </div>
  )
}

createRoot(document.getElementById('root')).render(<App />)
