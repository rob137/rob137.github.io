# Blog - Claude Memory

## Voice
- Rob's posts are compressed from ~25 mins of talking/dictation
- Keep the spoken quality - don't over-polish
- No melodrama
- No short sentences for dramatic effect - understated British tone, not punchy
- Avoid AI tells: "Not X because Y" + em dash, excessive hedging
- Push after every change - easier to review in browser
- Publish without asking: draft, self-edit, push, then tell Rob what changed (Rob, 1 Nov 2026: "you should just publish stuff... You don't need to stop and ask me each time")
- A winding opening is fine when the scene-setting earns the point; this is a blog post, not an essay, so don't front-load the big idea (1 Nov 2026)
- Raw dictation that touches work, colleagues, volunteering or personal life stays out of `_notes/` (the repo is public)

## Drafting workflow
1. Save raw transcript to `_notes/` first
2. Draft the post
3. **Before publishing: brutal self-edit pass**
   - What is the ONE core argument?
   - Cut anything that doesn't directly serve it
   - Interesting ≠ essential
   - Don't be polite about your own output
   - The raw transcript is preserved - nothing is truly lost
4. Images: every post opens with something beautiful, a real work rather than a generated image (Rob, 8 Oct 2026: generated images "were always the wrong tack"; relevance to the post is optional). Paintings, prints, photographs, maps, botanical and scientific plates, graffiti, textiles, anything that would look good on a wall. Source: Wikimedia Commons (or Flickr, museum open-access collections) with a licence we can use: public domain, CC0, CC BY or CC BY-SA, checked on the file page. `_notes/taste.md` is the brief for choosing (palette, mood, types that work, what is rejected) and `_notes/paintings.md` is the register of works already used: pick in that spirit, vary medium, period, artist and palette, and never reuse one. Add every new pick to that register. Prefer works that are landscape in the original (Rob, 8 Oct 2026), so the whole work is shown; crop a portrait work to a 3:2 detail when it is clearly the better picture, a judgement call not a ban. Download via the Commons API at about 1600px, save as webp under `assets/images/`, and write the image as `![alt](/assets/images/x.webp){: width="W" height="H"}` with the file's real pixel size, so the browser reserves the space before it loads (the same `width`/`height` go on drawing `<img>` tags). Under it an italic caption line: *Artist, Title (year). [Wikimedia Commons](file page)*, with *, detail* after the year when cropped and the licence name for CC works, e.g. *, CC BY-SA 4.0*. Before settling, read the title and the picture together as a stranger skimming the index would: no children, nudity or anything suggestive next to a title that could turn it into a joke or a leer (Knees Out over two small girls, Vibe Orchestration over Degas's ballet girls, 9 Oct 2026), and no work that arrives with its own public row (Hylas and the Nymphs). A nude that is beside the point of the post is dodgy on a work blog even when the painting is famous. If Rob has an image in mind he will say; ask when unsure. Diagrams only where the post describes a structure the reader has to hold in their head; recipe and generators in `_notes/drawings/`, captions are labels not slogans.
5. Set publish times in GMT/UTC, not local UK time. Rob is in the UK; during BST, local time is UTC+1. Jekyll/GitHub Pages will not publish posts dated after the current UTC time, so use a clearly-past UTC timestamp such as `09:00:00 +0000` unless deliberately scheduling a future post.
6. Push

## Common issues
- Too many threads for word count (James Thompson feedback)
- Tailoring examples, Bangladesh suits etc = tangent, cut it
- Garden path sentences - use "when" as hinge to clarify

## Files
- `_notes/` - raw transcripts, fragments (tracked in git since 2026-07-06; public like the rest of the repo)
- `_posts/` - published posts
- `backlog.md` - ideas tracker
- `assets/images/` - post images
