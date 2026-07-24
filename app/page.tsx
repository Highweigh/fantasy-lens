const ArrowIcon = () => (
  <svg viewBox="0 0 20 20" aria-hidden="true">
    <path d="M4 10h11M11 5l5 5-5 5" />
  </svg>
);

const CheckIcon = () => (
  <svg viewBox="0 0 20 20" aria-hidden="true">
    <path d="m4.5 10 3.3 3.3L15.5 6" />
  </svg>
);

const LensMark = () => (
  <svg className="lens-mark" viewBox="0 0 42 42" aria-hidden="true">
    <circle cx="18" cy="18" r="11" />
    <path d="m26 26 10 10" />
    <path d="M13 20.5 17 16l3 3 5-6" />
  </svg>
);

const SignalBars = () => (
  <div className="signal-bars" aria-label="Illustrative matchup confidence chart">
    {[42, 66, 54, 83, 72, 91, 77].map((height, index) => (
      <span key={index} style={{ height: `${height}%` }} />
    ))}
  </div>
);

export default function Home() {
  return (
    <main>
      <nav className="nav shell" aria-label="Primary navigation">
        <a className="brand" href="#top" aria-label="Fantasy Lens home">
          <LensMark />
          <span>Fantasy Lens</span>
        </a>
        <div className="nav-links">
          <a href="#product">Product</a>
          <a href="#privacy">Data use</a>
          <span className="status-pill">
            <i />
            In development
          </span>
        </div>
      </nav>

      <section className="hero shell" id="top">
        <div className="hero-copy">
          <p className="eyebrow">League intelligence, made legible</p>
          <h1>
            See your league
            <br />
            <span>before Sunday does.</span>
          </h1>
          <p className="hero-text">
            Fantasy Lens is a read-only Yahoo Fantasy Football assistant that
            turns league context into focused matchup signals, roster analysis,
            and private Discord briefings.
          </p>
          <div className="hero-actions">
            <a className="button primary" href="#product">
              Explore the product <ArrowIcon />
            </a>
            <a className="button quiet" href="#privacy">
              View data practices
            </a>
          </div>
          <div className="trust-row">
            <span>
              <CheckIcon /> Read-only access
            </span>
            <span>
              <CheckIcon /> User-authorized
            </span>
            <span>
              <CheckIcon /> No wagering
            </span>
          </div>
        </div>

        <div className="product-preview" aria-label="Illustrative Fantasy Lens dashboard">
          <div className="preview-glow" />
          <div className="preview-window">
            <div className="window-top">
              <div className="window-brand">
                <LensMark />
                <div>
                  <small>WEEKLY LENS</small>
                  <strong>Matchup briefing</strong>
                </div>
              </div>
              <span className="week-badge">WEEK 8</span>
            </div>
            <div className="matchup">
              <div>
                <span className="team-avatar blue">NH</span>
                <small>NORTH HARBOR</small>
                <strong>126.4</strong>
              </div>
              <div className="versus">
                <span>PROJECTED</span>
                <b>VS</b>
              </div>
              <div>
                <span className="team-avatar gold">SC</span>
                <small>SUNDAY CLUB</small>
                <strong>119.8</strong>
              </div>
            </div>
            <div className="signal-card">
              <div className="signal-copy">
                <span>LINEUP SIGNAL</span>
                <strong>Measured edge</strong>
                <p>
                  Your flex depth and opponent availability create a narrow
                  projected advantage.
                </p>
              </div>
              <div className="score-ring">
                <span>64</span>
                <small>EDGE</small>
              </div>
            </div>
            <div className="lower-grid">
              <div className="chart-card">
                <div>
                  <small>CONFIDENCE TREND</small>
                  <b>+8.2%</b>
                </div>
                <SignalBars />
              </div>
              <div className="watch-card">
                <small>WATCHLIST</small>
                <ul>
                  <li>
                    <span className="dot amber" />
                    Injury status
                    <b>2</b>
                  </li>
                  <li>
                    <span className="dot green" />
                    Waiver signals
                    <b>4</b>
                  </li>
                  <li>
                    <span className="dot blue-dot" />
                    Matchup notes
                    <b>6</b>
                  </li>
                </ul>
              </div>
            </div>
          </div>
          <p className="preview-note">Illustrative interface · No live Yahoo data shown</p>
        </div>
      </section>

      <section className="principles">
        <div className="shell principle-grid">
          <p>Built for the decisions behind the score.</p>
          <div>
            <strong>01</strong>
            <span>League-aware</span>
          </div>
          <div>
            <strong>02</strong>
            <span>Read-only by design</span>
          </div>
          <div>
            <strong>03</strong>
            <span>Private by default</span>
          </div>
        </div>
      </section>

      <section className="product-section shell" id="product">
        <div className="section-heading">
          <p className="eyebrow">The product</p>
          <h2>From raw league data to a useful point of view.</h2>
          <p>
            Fantasy Lens is being designed around three deliberate steps—not a
            feed of numbers, but a briefing grounded in the rules and realities
            of each league.
          </p>
        </div>
        <div className="feature-grid">
          <article>
            <span className="feature-number">01</span>
            <div className="mini-icon rings">
              <i />
              <i />
              <i />
            </div>
            <h3>Connect context</h3>
            <p>
              With explicit OAuth authorization, Fantasy Lens imports the
              league settings, teams, roster state, matchups, transactions, and
              scoring context needed for relevant analysis.
            </p>
          </article>
          <article>
            <span className="feature-number">02</span>
            <div className="mini-icon lines">
              <i />
              <i />
              <i />
            </div>
            <h3>Find the signal</h3>
            <p>
              League-specific inputs are organized into clear roster,
              opponent, availability, and matchup signals—without changing a
              user&apos;s team.
            </p>
          </article>
          <article>
            <span className="feature-number">03</span>
            <div className="mini-icon message">
              <i />
              <i />
            </div>
            <h3>Deliver the brief</h3>
            <p>
              Private summaries are formatted for a compact dashboard and
              opt-in Discord delivery, helping users understand what deserves
              attention next.
            </p>
          </article>
        </div>
      </section>

      <section className="reviewer-section" id="privacy">
        <div className="shell reviewer-grid">
          <div className="reviewer-intro">
            <p className="eyebrow">For users &amp; API reviewers</p>
            <h2>Clear boundaries around every request.</h2>
            <p>
              Fantasy Lens is an early-stage, non-commercial project. The
              initial integration is intentionally small, read-only, and
              designed to minimize both access and retention.
            </p>
          </div>
          <div className="policy-list">
            <article>
              <span>Access</span>
              <div>
                <h3>User-authorized and read-only</h3>
                <p>
                  Yahoo Fantasy data is requested only after the user completes
                  OAuth authorization. The initial product will not edit
                  lineups, submit transactions, or alter leagues.
                </p>
              </div>
            </article>
            <article>
              <span>Purpose</span>
              <div>
                <h3>Analysis for private fantasy play</h3>
                <p>
                  Data is used to produce private league, roster, matchup, and
                  scoring analysis. Fantasy Lens does not support wagering,
                  advertising, or resale of Yahoo data.
                </p>
              </div>
            </article>
            <article>
              <span>Storage</span>
              <div>
                <h3>Minimal, operational retention</h3>
                <p>
                  Credentials will be encrypted and access tokens refreshed
                  through Yahoo OAuth. Cached data will be limited to what is
                  needed for low-volume operation and development.
                </p>
              </div>
            </article>
            <article>
              <span>Control</span>
              <div>
                <h3>Revocable by the user</h3>
                <p>
                  Users will be able to disconnect their Yahoo account and
                  revoke authorization. No Yahoo data is displayed publicly on
                  this website.
                </p>
              </div>
            </article>
          </div>
        </div>
      </section>

      <section className="roadmap shell">
        <div>
          <p className="eyebrow">Current status</p>
          <h2>A focused private beta, built in the open.</h2>
        </div>
        <div className="roadmap-track">
          <article className="active">
            <span>NOW</span>
            <h3>Foundation</h3>
            <p>OAuth design, league fixtures, privacy controls, and API access.</p>
          </article>
          <article>
            <span>NEXT</span>
            <h3>League lens</h3>
            <p>Read-only rosters, matchups, scoring context, and weekly briefs.</p>
          </article>
          <article>
            <span>LATER</span>
            <h3>Private beta</h3>
            <p>Small-group testing and opt-in Discord delivery.</p>
          </article>
        </div>
      </section>

      <footer>
        <div className="shell footer-grid">
          <div className="brand">
            <LensMark />
            <span>Fantasy Lens</span>
          </div>
          <p>
            An independent project in development. Not affiliated with or
            endorsed by Yahoo.
          </p>
          <p className="attribution">
            Fantasy data provided by{" "}
            <a href="https://football.fantasysports.yahoo.com/" rel="noreferrer">
              Yahoo Fantasy
            </a>
            .
          </p>
        </div>
      </footer>
    </main>
  );
}
