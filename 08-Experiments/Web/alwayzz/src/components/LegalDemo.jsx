import { useState } from 'react'
import { AlertTriangle, BookOpen, CheckCircle2, ExternalLink, ShieldAlert } from 'lucide-react'

const toneIcons = {
  grounded: CheckCircle2,
  abstain: AlertTriangle,
  refusal: ShieldAlert,
}

export function LegalDemo({ copy, standalone = false }) {
  const [activeId, setActiveId] = useState(copy.scenarios[0].id)
  const scenario = copy.scenarios.find(item => item.id === activeId) || copy.scenarios[0]
  const StatusIcon = toneIcons[scenario.tone] || BookOpen

  return (
    <section
      className={`demo-section${standalone ? ' demo-standalone' : ''}`}
      id="legal-demo"
      aria-labelledby="demo-title"
    >
      <div className="section-heading">
        <span className="eyebrow">{copy.eyebrow}</span>
        {standalone ? <h1 id="demo-title">{copy.title}</h1> : <h2 id="demo-title">{copy.title}</h2>}
        <p>{copy.subtitle}</p>
      </div>

      <div className="demo-shell">
        <div className="demo-tabs" role="tablist" aria-label={copy.questionLabel}>
          {copy.scenarios.map(item => {
            const isSelected = item.id === scenario.id
            return (
              <button
                key={item.id}
                type="button"
                role="tab"
                id={`tab-${item.id}`}
                aria-selected={isSelected}
                aria-controls={`panel-${item.id}`}
                className={`demo-tab${isSelected ? ' is-active' : ''}`}
                onClick={() => setActiveId(item.id)}
              >
                {item.tab}
              </button>
            )
          })}
        </div>

        <article
          className={`demo-card tone-${scenario.tone}`}
          role="tabpanel"
          id={`panel-${scenario.id}`}
          aria-labelledby={`tab-${scenario.id}`}
        >
          <div className="demo-query-row">
            <span className="demo-micro-label">{copy.questionLabel}</span>
            <p className="demo-question">« {scenario.question} »</p>
          </div>

          <div className={`status-pill status-${scenario.tone}`}>
            <StatusIcon size={15} aria-hidden="true" />
            <span>{scenario.badge}</span>
          </div>

          <div className="demo-blocks">
            <div className="demo-block">
              <h3>{copy.explanationLabel}</h3>
              <p>{scenario.explanation}</p>
            </div>

            <div className="demo-block demo-block-muted">
              <h3>{copy.sourceScopeLabel}</h3>
              <p>{scenario.sourceScope}</p>
            </div>
          </div>

          <div className="demo-citations">
            <h3>{copy.citationsLabel}</h3>
            <ul>
              {scenario.citations.map((cite, index) => (
                <li key={cite.url + index}>
                  <a href={cite.url} target="_blank" rel="noopener noreferrer">
                    <span className="cite-index">[{index + 1}]</span>
                    <span className="cite-meta">
                      <strong>{cite.title}</strong>
                      <small>{cite.publisher}</small>
                    </span>
                    <ExternalLink size={15} aria-hidden="true" className="cite-icon" />
                  </a>
                </li>
              ))}
            </ul>
          </div>

          <div className="demo-boundary-note">
            <strong>{copy.editionNoteLabel}:</strong> {scenario.editionNote}
          </div>
        </article>
      </div>
    </section>
  )
}
