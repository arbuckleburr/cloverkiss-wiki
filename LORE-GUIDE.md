# Lore Guide for the Clover Kiss Encyclopedia

This file is read at the start of every update run. It records the decisions that shape every page.

## What this site is

An in-universe encyclopedia of **Clover Kiss Cinema**, a six-seat art house cinema in rural Texas, written from the posts on the Bluesky account `@cloverkisscinema.club`. The account is a parody and satire project. The site's maintainer is Chance (GitHub `arbuckleburr`).

## Voice

- In-universe, deadpan, encyclopedic. The cinema is a real institution within the story and describes itself with institutional calm.
- American spelling (color, theater, gray).
- Do not explain the joke. Report the absurd as plainly as if it were a zoning notice.
- Keep pages short. Prefer a bulleted list of dated facts to long prose.

## Canon rules

- **All is lore.** If the account said it, include it where it reasonably can be.
- Contradictions stay visible ("sources differ"); do not resolve them.
- Pages cite posts with `{{< p "RKEY" >}}`, where RKEY is the last segment of the post URI (the `rkey` field in `data/posts.json`).
- Real people are treated as fact within the story. See "Held for review" below for exceptions.
- Individual contributors are never named or credited. Do not link to or quote posts by other accounts. Replies are included only as the cinema's own text.
- Text only. Describe images in words; do not copy or embed them. Logos are fine.
- Do not edit the account's own text when quoting; prefer paraphrase on pages and keep verbatim text in the archive.

## Held for review (do not publish; list in the pull request)

Flag these in the PR description under "Needs Chance's call", and leave them out of the site until approved:

- Serious allegations about real, living people: crimes, abuse, sexual conduct, medical conditions, death.
- Posts that threaten or invite harm to a real person.
- Posts that could identify or target a private individual.

Items already held (not on the site): Alanis Morissette, Quentin Tarantino (feet), Viggo Mortensen, Ryan Reynolds, Kevin Spacey, James Woods, J. K. Rowling, Donald Trump, Maggie Smith, Tapio Koskinen, Tilly Norwood (creators), Winona Ryder, Harrison Ford, Sandra Bullock, Mel Gibson, Werner Herzog.

## Structure

- `src/` holds the authored Markdown. `content/` is generated; do not edit it.
- `[[Page Title]]` and `[[Page Title|label]]` link to pages by title or `also:` alias. The build also auto-links the first mention of every known title or alias on each page.
- Links to pages that do not exist render red and are reported by the build. A page exists once it has an article or is listed on a collection page (for example [[Minor Figures]] holds one-off people).
- Sections: `characters`, `places`, `creatures`, `organizations`, `concepts`, `events`. Top-level pages: About, Celebrity Appearances, Timeline.
- A new recurring person, place, or running gag gets its own page. One-offs go on a collection page (Minor Figures, Celebrity Appearances, Notable Incidents, Festivals and Special Events, Resident Fauna).

## Weekly update (Sundays, 2:00 p.m. Central)

1. `python3 tools/fetch_posts.py --since <date of last archive entry>` to merge new posts into `data/posts.json`.
2. Read the new posts. Update existing pages, add new pages, and add a dated entry to the right Timeline period.
3. `python3 tools/build.py` and `hugo` to verify the build, with no new red links unless intended.
4. Commit to a new branch `weekly/YYYY-MM-DD` and open a pull request. **Never merge.** Put "Needs Chance's call" items in the description.
