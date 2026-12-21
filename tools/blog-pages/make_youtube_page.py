"""Builds youtube-channel.html, the YouTube Channel page of mentalmusings6.blogspot.com.
Input: playlists.tsv (id <TAB> title, from the channel's Playlists tab, 21 Dec 2026). Output: youtube-channel.html.
Run: python3 make_youtube_page.py playlists.tsv. Written by Claude (Nava Vaibhavam session), 21 Dec 2026."""
import sys, html
PL = dict(l.rstrip('\n').split('\t')[::-1] for l in open(sys.argv[1]) if l.strip())
ID = {t: i for t, i in PL.items()}
def find(prefix):
    hits = [t for t in ID if t.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]
# (group heading, blurb, [(title prefix, short label)])
GROUPS = [
 ("Learn Samskrta from the start", "Grammar for beginners, one step at a time, in English (Pravesha is in Kannada).", [
   ("Pravesha", "Pravesha: beginner Samskrta, explained in Kannada"),
   ("Varna Varnanam", "Varna Varnanam: the alphabet, its sounds and script"),
   ("Sandhi in Samskrta", "Sandhi: the complete series"),
   ("Svara Sandhi", "Svara sandhi (vowels)"),
   ("Hal (Vyanjana)", "Hal sandhi (consonants)"),
   ("Visarga Sandhi", "Visarga sandhi"),
   ("Naama Pada", "Nāma pada: nouns made easy"),
   ("Ajanta Pumlinga", "Ajanta puṃliṅga śabdas"),
   ("Ajanta Streelinga", "Ajanta strīliṅga śabdas"),
   ("Ajanta Napumsakalinga", "Ajanta napuṃsakaliṅga śabdas"),
   ("Halanta Pumlinga", "Halanta puṃliṅga śabdas"),
   ("Halanta Streelinga", "Halanta strīliṅga śabdas"),
   ("Halanta Napumsakalinga", "Halanta napuṃsakaliṅga śabdas"),
   ("Sarvanama", "Sarvanāma: pronouns"),
   ("Sankhya", "Saṅkhyā: numbers"),
   ("Ti~ganta", "Tiṅanta: verbs (dhātus) made easy"),
 ]),
 ("School and college lessons", "Every lesson of the textbook, explained.", [
   ("Nandini Class 10", "Nandinī, Class 10, Karnataka SSLC"),
   ("Shemushi Class 10", "Śemuṣī, Class 10, CBSE"),
   ("Shevadhi", "Śevadhi, 2nd PUC, Karnataka"),
 ]),
 ("Bhagavad Gītā", "Chant every verse correctly with Vaamshii, then study its meaning.", [
   ("Vaamshii Introduction", "Vaamshii: Gītā pronunciation made simple (start here)"),
   ("Bhagavad Gita Chanting for Beginners", "Chanting for beginners, all 18 chapters"),
   ("Bhagavad Gita Chanting Practice", "Chanting practice"),
   ("Bhagavad Gita Discussions", "Discussions, chapters 7 to 11, verse by verse"),
 ]),
 ("Upaniṣads, mantras and Vedic hymns", "", [
   ("Mundaka Upanishad", "Muṇḍaka Upaniṣad, verse by verse"),
   ("Gayatri Mantra Bhashya", "Gāyatrī mantra bhāṣya"),
   ("Veda Sooktas", "Veda sūktas, stotras and songs, with translation"),
 ]),
 ("Stotras and sahasranāmas, with meanings", "", [
   ("Lalita Sahasranama", "Lalitā Sahasranāma"),
   ("Shiva Sahasranama", "Śiva Sahasranāma"),
   ("Soundarya Lahari | Meanings", "Saundarya Laharī: meanings (English and Kannada)"),
   ("Soundarya Lahari Full", "Saundarya Laharī: all 100 ślokas recited"),
   ("Shivananda Lahari", "Śivānanda Laharī"),
   ("Bhaja Govindam", "Bhaja Govindam"),
   ("Devi Aparadha", "Devī Aparādha Kṣamāpana Stotram"),
   ("Rudra Lalitaa", "Rudra, Lalitā and Trika"),
 ]),
 ("Just for fun", "", [
   ("Vilaasa Villa", "Vilāsa Villa: science, songs, plays and tongue-twisters in Samskrta"),
 ]),
]
used = [find(p) for _, _, items in GROUPS for p, _ in items]
missing = set(ID) - set(used)
assert not missing and len(used) == len(set(used)), missing
VIDEOS = [  # (id, caption) kept from the old page; titles checked with YouTube oEmbed 21 Dec 2026
 ("E8SEVYe2d0A", "Varna Varnanam 1: where the letters and sounds of Samskrta come from"),
 ("1893Ov46lgg", "Bhāratīya Vijñānam: ancient and modern science (Nandinī, Class 10, SSLC)"),
 ("5ZN6_N52Ce4", "Prāṇebhyo'pi Priyaḥ Suhṛt: friends dearer than life (Śemuṣī, Class 10, CBSE)"),
 ("mhBvt-IVetE", "Bhaja Govindam, part 5: ślokas 25 to 33"),
 ("GjcLPb4WzT4", "Aigiri Nandini (Mahiṣāsuramardinī Stotram) with translation"),
 ("mWilaU9OYjg", "Prayāsa: a motivational song in Samskrta"),
]
CH = "https://www.youtube.com/@samskrtanandini2679"
e = html.escape
out = ['<!-- YouTube Channel page of mentalmusings6.blogspot.com. Rewritten 21 Dec 2026 by make_youtube_page.py: all 35 playlists, grouped, plus six videos. Source kept in sudarshanr0.github.io/tools/blog-pages/. -->',
'''<style>
.post-body { --g-head: #8A4B00; --g-link: #7A4100; --g-btn: #E8A33A; --g-line: #dccfb4; --g-card: rgba(140,90,0,.05); --g-tag: #8A4B00; }
body.dark-mode .post-body { --g-head: #FFB84D; --g-link: #FFD580; --g-btn: #FFB84D; --g-line: #444; --g-card: rgba(0,0,0,.25); --g-tag: #FFD580; }
/* "html body .post-body" outranks the theme's ".post-body a" and "body.dark-mode .post-body a" link colours, in light and dark mode */
.yt-head { display: grid; grid-template-columns: 120px 1fr; gap: 20px; align-items: center; padding: 16px 18px; border: 1px solid var(--g-line); border-radius: 10px; background: var(--g-card); margin: 0 0 20px; }
.yt-head img { width: 100%; border-radius: 50%; display: block; }
html body .post-body .yt-head h2 { margin: 0 0 6px; color: var(--g-head) !important; }
.yt-head p { margin: 0 0 10px; }
html body .post-body .yt-btns a { display: inline-block; margin: 4px 8px 4px 0; padding: 6px 14px; border-radius: 18px; border: 1px solid var(--g-btn); color: var(--g-link) !important; text-decoration: none; }
html body .post-body .yt-btns a.main { background: var(--g-btn); color: #111 !important; font-weight: bold; }
.yt-vids { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 18px; margin: 12px 0 24px; }
.yt-vid .fr { position: relative; padding-top: 56.25%; border-radius: 8px; overflow: hidden; background: #000; }
.yt-vid iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.yt-vid p { margin: 6px 0 0; font-size: 14px; }
.yt-grp { padding: 12px 18px 6px; border: 1px solid var(--g-line); border-radius: 10px; margin: 0 0 16px; background: var(--g-card); }
html body .post-body .yt-grp h3 { margin: 0 0 4px; color: var(--g-head) !important; }
.yt-grp .note { margin: 0 0 6px; font-style: italic; opacity: .85; }
.yt-grp ul { margin: 6px 0 8px 18px; padding: 0; columns: 2 260px; column-gap: 28px; }
.yt-grp li { margin: 4px 0; break-inside: avoid; }
html body .post-body .yt-grp a { color: var(--g-link) !important; }
@media (max-width: 600px) { .yt-head { grid-template-columns: 1fr; } .yt-head img { max-width: 110px; } }
</style>''',
f'''<div class="yt-head">
  <a href="{CH}"><img src="https://nv.allbig.in/img/youtube-samskrta-nandini.jpg" alt="Samskrta Nandini" /></a>
  <div>
    <h2>Samskrta Nandini</h2>
    <p>Here is some infotainment! Here is some fun! Here is some Samskrtam! Learn Samskrta the easy way: grammar for beginners, the Class 10 and PUC textbooks, the Bhagavad Gītā chanted correctly, and the Upaniṣads and stotras with their meanings, in English and Kannada.</p>
    <p class="yt-btns"><a class="main" href="{CH}?sub_confirmation=1">Subscribe on YouTube</a><a href="{CH}/playlists">All playlists</a><a href="{CH}/videos">Latest videos</a></p>
  </div>
</div>''',
'<h2>A few videos to get you hooked</h2>', '<div class="yt-vids">']
for v, cap in VIDEOS:
    out.append(f'<div class="yt-vid"><div class="fr"><iframe src="https://www.youtube.com/embed/{v}" title="{e(cap)}" loading="lazy" allowfullscreen="" allow="accelerometer; encrypted-media; picture-in-picture"></iframe></div><p>{e(cap)}</p></div>')
out.append('</div>')
out.append(f'<h2>All {len(used)} playlists</h2>')
for head, note, items in GROUPS:
    out.append(f'<div class="yt-grp"><h3>{e(head)}</h3>' + (f'<p class="note">{e(note)}</p>' if note else '') + '<ul>')
    for p, label in items:
        out.append(f'<li><a href="https://www.youtube.com/playlist?list={ID[find(p)]}">{e(label)}</a></li>')
    out.append('</ul></div>')
out.append('''<h2>Websites that go with the videos</h2>
<ul>
<li><a href="https://allbig.in/pronunciation/">Vaamshii on allbig.in</a>: every verse of the Gītā split for chanting, to practise along with the chanting playlists.</li>
<li><a href="https://allbig.in/maatrika-peetha/">Mātṛkā Pīṭha</a>: the 51 letters of the alphabet as goddesses, a companion to Varna Varnanam.</li>
<li><a href="https://nv.allbig.in/dhatu/">Dhātus by meaning on nv.allbig.in</a>: all the verb roots of the Dhātupāṭha grouped by meaning, for the Tiṅanta series.</li>
<li><a href="https://nv.allbig.in/">Nava Vaibhavam</a>: 750 uncommon Samskrta words, with a new word every morning.</li>
</ul>
<p>The author's books are on the <a href="https://mentalmusings6.blogspot.com/p/buy-books.html">Books</a> page.</p>''')
open('youtube-channel.html', 'w').write('\n'.join(out) + '\n')
print(len(used), 'playlists,', len(VIDEOS), 'videos')
