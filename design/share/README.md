# Share images

Images for emails and WhatsApp, in the same style as the site's link previews. Open `index.html` to see them all.

| Folder | Size | Show at | Use |
| --- | --- | --- | --- |
| `email/01`–`05` | 1200 × 400 | 600 × 200 | Email headers: journey, pod and five gates, light and dark |
| `email/06`, `06b` | 1200 × 240 | 600 × 120 | Email signature banner, light and dark |
| `email/06c` | 1200 × 120 | 600 × 60 | Slim one-line email signature |
| `email/07`–`11` | 1200 × 560 | 600 × 280 | One banner per case study |
| `whatsapp/12`–`21` | 1080 × 1080 | Full size | Squares for chats, groups and posts: hero, pod, gates and each case study |
| `whatsapp/22` | 1080 × 1920 | Full size | WhatsApp Status. The bottom stays clear for the reply bar |

In HTML emails, set the display size and alt text, for example:

```html
<img src="01-email-header-journey.png" width="600" height="200" alt="NewtonSchool Studio: Hard problems. Software in production." style="display:block;border:0;max-width:100%;height:auto;">
```

To change them, edit `scripts/case-art/share.py`, then run `python3 -B scripts/case-art/share.py` from the repo root. The art comes from the site's own pixel grids, so changes there carry over. Shared images don't show the "LIVE" lettering from the journey art.
