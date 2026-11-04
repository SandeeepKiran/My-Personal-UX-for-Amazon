# Brag plan: Elemental Sight - My Personal UX for Amazon (v5.3.0)

## Answers
- **What it is:** A browser extension (Chrome, Edge, Firefox) that shows what an Amazon page hides and removes the noise.
- **Who it is for:** People who shop on amazon.in or amazon.com.
- **What it does for them:** The real price before Buy (fees next to the price, coupons applied), price per 100 g in search, which cart items earn cashback.
- **What sets it apart:** It does not only hide clutter. It *reveals* facts: fees, third-party seller, unit price, cashback tracking.
- **Most impressive claim:** "+₹40 delivery fee" appears next to the ₹899 price.
- **Visual hook:** The new name is the angle. "Elemental Sight" (the Genshin ability that makes hidden things glow): one click sends a wave across the page, and the hidden facts light up in gold.
- **Real UI shown:** The real extension running in Chromium on the repo's local Amazon-like test pages (`tests/fixtures`, Mousy data only). Nothing from the live site, no account.
- **Tone:** `polished` with a little game flavour. Dark ink background, gold glow, cyan sight wave. (Not the teal profile gradient.)
- **Share caption:** Elemental Sight: one click, and Amazon shows you what it hides.

## Storyboard (1920x1080, 30 fps, 21.6 s, 100 BPM, cuts on beats of 0.6 s)

| # | Time | Scene | Left text | Page frame |
|---|------|-------|-----------|------------|
| 1 | 0.0-3.0 | Hook | "Amazon, as usual" / "The price says ₹899." / "Look closer." | Product page, extension off. Camera zooms into the buy box, zooms out; cursor moves to the round settings button. |
| 2 | 3.0-7.2 | Reveal | "One click" / **Elemental Sight** / "My Personal UX for Amazon. It shows what the page hides." | Click. A cyan sight wave expands from the button and wipes the page to the clean version. Gold glows: seller, fee, coupon. |
| 3 | 7.2-10.8 | Price | "Product page" / "See the real price." + 4 tags (+₹40 delivery fee, coupon applied, Keepa + Price History, third-party seller) | Camera zooms on price block; tags sync with glows. |
| 4 | 10.8-14.4 | Search | "Search" / "Compare by the 100 g." / "Sponsored results gone. Few ratings flagged." | Dip to search page (off), click, sight wave to clean search. Glows on unit price and "Only 37 ratings". |
| 5 | 14.4-18.0 | Cart | "Cart" / "Know what earns cashback." / "Tracked or not, item by item. Delivery fees in red." | Cart with cashback banner and item list. Glows: banner, list, fee. |
| 6 | 18.0-21.6 | Outro | Icon + **Elemental Sight** / "See what Amazon hides." / Chrome · Edge · Firefox / "No data leaves your browser." / "Made with ❤️ by Mousy!" | Real settings popup slides in and scrolls to the footer. |

Poster: settled end of scene 2 (t = 6.6 s).

## Sound
Synthesized in `work/audio.py`: 100 BPM, D minor (Dm - Bb - F - C), warm pad + plucked arpeggio, soft kick from the first click.
Sight waves = low swell + rising chime in D minor pentatonic. Glows = soft bell notes in key. Mixed under the music.
