# How this site was made (not part of the website)

A copy of the cCc Main SK7 site (ladyqwickske/sk7academy), made with tb-chesttracker's
`clan-db-worker/tools/new-clan-site.mjs` (name "cCc Legends SK7", login keys `sk7l_`, Worker
https://legendssk7-db.ccc-hq.com/, address sk7legends.ccc-hq.com, colours kept as they were), then:

- `fresh-greens-palette.py <site folder>`: the "Fresh Greens" palette, **light** so it is easy to
  tell apart from the two dark SK7 sites: Champagne Mist pages fading from a pale yellow-green dawn
  to a blushed corner, cream cards, a dark Hunter Green menu bar, Hunter Green titles and buttons,
  Blushed Brick headings, Sage lines, deep green text.
- config.js: the menu bar's links (Champagne Mist, the open page in Yellow Green), a Blushed Brick
  Login button, ticks, scrollbars and selected text.
- calendar.html: the event labels in darker shades, readable on light days.
- portal-auth.js: the "Restricted page" box as a cream card.
- help-content.js: the help panels dark green with a Yellow Green accent (help.js is made for dark panels).
- dashboard.html: the chest dashboard is on (the Main SK7 site hides it as a test clan).
- `fresh-greens-icons.py <ccc-sk7 folder> <site folder>`: the icons from cCc 276 SK7's, emerald →
  hunter / yellow green, gold → Champagne Mist. The crest still reads "276 SK7".

Still to do by hand:
- DNS: a CNAME record sk7legends → ladyqwickske.github.io, then Pages on with custom domain sk7legends.ccc-hq.com.
- Add https://sk7legends.ccc-hq.com as an authorized JavaScript origin on the Google sign-in client.
- The Worker's ALLOWED_CLANS must be the in-game clan name the chest tracker sends.
