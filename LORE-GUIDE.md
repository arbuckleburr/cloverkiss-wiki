# Lore Guide for the Clover Kiss Encyclopedia

This file is read at the start of every update run. It records the decisions that shape every page.

## What this site is

An in-universe encyclopedia of **Clover Kiss Cinema**, a six-seat art house cinema in rural Texas, written from the posts on the Bluesky account `@cloverkisscinema.club`. The account is a parody and satire project. The site's maintainer is Chance (GitHub `arbuckleburr`).

## Voice

- In-universe, deadpan, encyclopedic. The cinema is a real institution and describes itself with institutional calm. Everything on the site is reported as real; never describe anyone as a "character," and never refer to "the story."
- American spelling (color, theater, gray).
- Do not explain the joke. Report the absurd as plainly as if it were a zoning notice.
- Keep pages short. Prefer a bulleted list of dated facts to long prose.

## Canon rules

- **All is lore.** If the account said it, include it where it reasonably can be.
- Contradictions stay visible ("sources differ"); do not resolve them.
- Pages cite posts with `{{< p "RKEY" >}}`, where RKEY is the last segment of the post URI (the `rkey` field in `data/posts.json`).
- Real people are reported as fact, exactly as the account reports them. Add nothing to what a post says.
- Individual contributors are never named or credited. Do not link to or quote posts by other accounts. Replies are included only as the cinema's own text.
- Text only. Describe images in words; do not copy or embed them. Logos are fine.
- Do not edit the account's own text when quoting; prefer paraphrase on pages and keep verbatim text in the archive.

## Nothing is held back

Every post is eligible for an article, including those about real people. Chance has decided that nothing is withheld, now or in future. Word each item faithfully, deadpan, and add nothing beyond what the post says.

## Structure

- `src/` holds the authored Markdown. `content/` is generated; do not edit it.
- `[[Page Title]]` and `[[Page Title|label]]` link to pages by title or `also:` alias. The build also auto-links the first mention of every known title or alias on each page.
- Links to pages that do not exist render red and are reported by the build. A page exists once it has an article or is listed on a collection page (for example [[Minor Figures]] holds one-off people).
- Sections: `people`, `places`, `creatures`, `organizations`, `concepts`, `events`. Top-level pages: About, Celebrity Appearances, Timeline.
- A new recurring person, place, or recurring matter gets its own page. One-offs go on a collection page (Minor Figures, Celebrity Appearances, Notable Incidents, Festivals and Special Events, Resident Fauna).

## Weekly update (Sundays, 2:00 p.m. Central)

1. `python3 tools/fetch_posts.py --since <date of last archive entry>` to merge new posts into `data/posts.json`.
2. Read the new posts. Update existing pages, add new pages, and add a dated entry to the right Timeline period.
3. `python3 tools/build.py` and `hugo` to verify the build, with no new red links unless intended.
4. Commit to a new branch `weekly/YYYY-MM-DD` and open a pull request. **Never merge.** In the description, list what changed and any contradictions with existing pages.
