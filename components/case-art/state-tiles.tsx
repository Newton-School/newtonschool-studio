import styles from "./case-art.module.css";

const loaded = ["Gujarat", "Jammu and Kashmir", "Maharashtra", "Meghalaya", "Puducherry", "Tamil Nadu", "Uttar Pradesh"];
const queued = ["Madhya Pradesh", "Andhra Pradesh", "Assam", "Kerala", "Manipur", "Punjab"];

export function StateTiles() {
  return <div className={styles.coverage} role="group" aria-label="Scraper coverage">
    <div className={styles.coverageHead}><strong>Scrapers built for 13 states</strong><p>Seven were loaded into the database when Version 1 closed. The other six had been scraped and were waiting to be loaded.</p></div>
    <div className={styles.tiles} role="list">
      {loaded.map((name) => <div role="listitem" className={styles.loaded} key={name}><i aria-hidden="true" /><strong>{name}</strong><span>Scraper built, loaded</span></div>)}
      {queued.map((name) => <div role="listitem" key={name}><i aria-hidden="true" /><strong>{name}</strong><span>Scraper built, queued</span></div>)}
    </div>
  </div>;
}
