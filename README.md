# Clover Kiss Encyclopedia

An in-universe encyclopedia for Clover Kiss Cinema, the satirical six-seat art house cinema at [@cloverkisscinema.club](https://bsky.app/profile/cloverkisscinema.club).

This site is a work of satire and fiction. Please consult your dictionary and chill.

## Build

```
python3 tools/build.py        # src/ -> content/, links, and the post archive
hugo --baseURL "/"            # build into public/
hugo server                   # preview locally
```

Authoring and update rules are in [LORE-GUIDE.md](LORE-GUIDE.md). The site builds with [Hugo](https://gohugo.io/) (free, open source) and deploys to GitHub Pages.
