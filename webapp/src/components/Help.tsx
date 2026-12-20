import { WELCOME_KEY } from './Welcome'

export function Help() {
  return (
    <article className="help">
      <h1>How to use Lectern</h1>
      <p className="lead">One screen does one thing. Use the bar at the top of a lecture to switch.</p>
      <ol className="steps">
        <li><h2>Explain</h2><p>What the slide teaches, in words: an overview first, then the parts, how they relate,
          formulas and tables. Choose “Brief” in Settings to hear only the overview.</p></li>
        <li><h2>Listen</h2><p>An optional spoken version of the slide, with a transcript. It never starts by itself.
          Press Play, pause any time, and set the speed from 0.75x to 3x. It says only what the description says.</p></li>
        <li><h2>Braille</h2><p>Make a braille file (Unified English Braille, grade 2) for the whole lecture and
          download it for a braille display, the APH Monarch (32 cells), or an embosser.</p></li>
      </ol>
      <p><button onClick={() => { localStorage.removeItem(WELCOME_KEY); location.hash = '#/' }}>Show the welcome guide again</button></p>
      <h2>The accuracy badge</h2>
      <p>Under each slide title, the badge says whether the description was compared with the slide. “Checked: 16 claims,
        all supported” means each fact was confirmed. “Needs a person to check” means something could not be confirmed.
        Open “Show the check report” to see every claim.</p>
      <h2>Review (for Student Accessibility Services staff)</h2>
      <p>The Review page lists slides that need a person. Read the description, correct it, and approve it.
        You can also add a lecture from a PDF, a research paper, or a YouTube address on the Lectures page.</p>
      <h2>Moving around with a screen reader</h2>
      <ul>
        <li>Press H to jump between headings. Each slide starts with a level 2 heading.</li>
        <li>The slide list is a navigation region named “Slides”. The current slide is marked “current”.</li>
        <li>When you choose another slide, the reader moves to its heading.</li>
      </ul>
      <h2>Adding big lectures and books</h2>
      <p>Choose the PDF, then Lectern reads the page titles once and proposes the chapters. Keep all of them or only the ones
        you need, and choose whether to make narration. Pages are then explained and checked 8 at a time, and each slide opens
        as soon as its batch is done. If a batch fails, retry it without starting over.</p>
      <ul>
        <li>Files up to 200 MB.</li>
        <li>Chapters are found in the first 400 pages; later pages are grouped 10 at a time.</li>
        <li>Each batch of 8 pages may take up to 15 minutes.</li>
        <li>For research papers, only pages with figures, tables or equations are explained.</li>
        <li>YouTube: up to 12 frames and the English captions.</li>
      </ul>
      <h2>Please know</h2>
      <ul>
        <li>Descriptions and answers are made by an AI model and can be wrong.</li>
        <li>Braille has been checked by software only, not yet by a braille reader.</li>
        <li>This is a student prototype (COMP 8117, University of Windsor). It has not yet been tested with blind or low vision students.</li>
      </ul>
    </article>
  )
}
