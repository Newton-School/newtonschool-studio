import styles from "./case-art.module.css";

const total = 13;

export function StateTiles() {
  return <div className={styles.coverage} role="group" aria-label="Scraper coverage">
    <div className={styles.coverageHead}><strong>Scrapers built for 13 states</strong><p>They collect schemes, scholarships and jobs, and fill the same schema.</p></div>
    <div className={styles.tiles} role="list">
      {Array.from({ length: total }, (_, index) => <div role="listitem" className={styles.loaded} key={index}><i aria-hidden="true" /><strong>State {index + 1}</strong><span>Scraper built</span></div>)}
    </div>
  </div>;
}
