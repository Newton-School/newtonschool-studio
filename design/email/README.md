# Email header

`newtonschool-studio-email-header.png` is 1200 × 400. Show it at **600 × 200** in emails, so it stays sharp on high-density screens:

```html
<img src="newtonschool-studio-email-header.png" width="600" height="200" alt="NewtonSchool Studio: Hard problems. Software in production." style="display:block;border:0;max-width:100%;height:auto;">
```

It is built with the link previews in `public/og/`. To change it, edit `scripts/case-art/social.py`, then run `python3 -B scripts/case-art/social.py` from the repo root.
