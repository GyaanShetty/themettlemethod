// One lesson a day for the website. The full library is never sent to the browser:
// only the lesson for the visitor's date is returned. The visitor may send their local
// date (?d=YYYY-MM-DD) so the day turns at their midnight, but it is clamped to within
// one day of the server's date, so no one can read ahead.
const LESSONS = require("./_lessons.json");

const DAY = 86400000;
const iso = t => new Date(t).toISOString().slice(0, 10);

module.exports = (req, res) => {
  const now = Date.now();
  let date = iso(now);
  const asked = String((req.query && req.query.d) || "");
  if (/^\d{4}-\d{2}-\d{2}$/.test(asked)) {
    const t = Date.parse(asked + "T00:00:00Z");
    if (!Number.isNaN(t) && Math.abs(t - Date.parse(date + "T00:00:00Z")) <= DAY) date = asked;
  }
  if (!LESSONS.length) {
    res.status(503).json({ error: "No lessons yet" });
    return;
  }
  // The scheduled lesson for that date; before the first date, the first lesson; after the
  // last, the schedule wraps round so a lesson is always open.
  const first = Date.parse(LESSONS[0].date + "T00:00:00Z");
  const day = Math.floor((Date.parse(date + "T00:00:00Z") - first) / DAY);
  const i = ((day % LESSONS.length) + LESSONS.length) % LESSONS.length;
  const exact = LESSONS.find(l => l.date === date);
  const l = exact || LESSONS[day < 0 ? 0 : i];
  res.setHeader("Cache-Control", "public, s-maxage=600, stale-while-revalidate=3600");
  res.status(200).json({
    date,
    slug: l.slug, title: l.title, pillar: l.pillar, number: l.number, summary: l.summary,
    headline: l.headline, example: l.example, task: l.task, html: l.html, image: l.image,
  });
};
