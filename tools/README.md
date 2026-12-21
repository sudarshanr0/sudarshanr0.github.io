# tools/: sources for the blog mentalmusings6.blogspot.com

Blogger keeps only the latest version of a page. These are copies of the pages and gadgets written for
the blog in December 2026, so they can be restored, reviewed or edited. They are not part of the profile
site itself.

## blog-pages/
Each `.html` file is the body of one Blogger **page**. To publish one:
1. In Blogger, open Pages and edit the page.
2. Switch to HTML view.
3. Replace everything with the file's contents, and click Update.

| File | Blogger page | Notes |
|---|---|---|
| `start-here.html` | Start Here (`/p/start-here.html`) | All 82 posts in reading paths, plus "Beyond the blog" |
| `buy-books.html` | BUY BOOKS (`/p/buy-books.html`) | The four books with covers, then the websites and the YouTube channel. Colours work in the blog's light and dark modes |
| `youtube-channel.html` | YouTube Channel (`/p/youtube-channel.html`) | Generated: see below |
| `acknowledgement.html` | Acknowledgement (`/p/acknowledgement.html`) | The author's page, unchanged, followed by the part played by Claude (Anthropic) and the dates of the books and websites |
| `*.old.html` | — | The pages as they were before the December 2026 rewrite |

**YouTube Channel page.** `make_youtube_page.py` builds `youtube-channel.html` from
`youtube-playlists.tsv`, which lists each playlist's id and title, taken from the channel's Playlists
tab. Every playlist has to be placed in a group in the script; it refuses to run if one is missing.
When a playlist is added on YouTube:
1. Add its line to the `.tsv`.
2. Put it in a group in the script.
3. Run:
```bash
python3 make_youtube_page.py youtube-playlists.tsv
```
4. Publish the new `youtube-channel.html` as above.

## blog-search/
`blog-search-gadget.html` is the spelling-tolerant search, a Blogger HTML/JavaScript gadget. With it,
*kamakshi*, *kaamaakshi* and *Kāmākṣī* find the same posts.
- Install it from Layout → Add a Gadget → HTML/JavaScript.
- The script must stay ASCII-only. Blogger turns non-ASCII characters in gadget scripts into HTML
  entities, which breaks the script.

The All Posts page (`/p/all-articles.html`) has the same spelling folding built into its own search box.

## Credit
These pages and tools were written by Claude (Anthropic) at the author's request, December 2026.
