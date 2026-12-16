export function Help() {
  return (
    <article className="help">
      <h1>How to use SPLASH Lecture Access</h1>
      <p className="lead">One screen does one thing. Use the bar at the top of a lecture to switch.</p>
      <ol className="steps">
        <li><h2>Explain</h2><p>What the slide teaches, in words: an overview first, then the parts, how they relate,
          formulas and tables. Choose “Brief” in Reading settings to hear only the overview.</p></li>
        <li><h2>Ask</h2><p>Type a question about the slide you are on, then ask follow-ups. Answers use only what
          is on that slide. If the slide does not show something, it says so.</p></li>
        <li><h2>Braille</h2><p>Make a braille file (Unified English Braille, grade 2) for the whole lecture and
          download it for a braille display, the APH Monarch (32 cells), or an embosser.</p></li>
      </ol>
      <h2>Moving around with a screen reader</h2>
      <ul>
        <li>Press H to jump between headings. Each slide starts with a level 2 heading.</li>
        <li>The slide list is a navigation region named “Slides”. The current slide is marked “current”.</li>
        <li>When you choose another slide, the reader moves to its heading.</li>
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
