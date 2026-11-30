import styles from "./case-art.module.css";

const loaded = 7;
const total = 13;

export function StateTiles() {
  return <div className={styles.coverage} role="group" aria-label="Scraper coverage">
    <div className={styles.coverageHead}><strong>Scrapers built for 13 states</strong><p>Seven were loaded into the database when Version 1 closed. The other six had been scraped and were waiting to be loaded.</p></div>
    <div className={styles.tiles} role="list">
      {Array.from({ length: total }, (_, index) => <div role="listitem" className={index < loaded ? styles.loaded : undefined} key={index}><i aria-hidden="true" /><strong>State {index + 1}</strong><span>Scraper built, {index < loaded ? "loaded" : "queued"}</span></div>)}
    </div>
  </div>;
}
