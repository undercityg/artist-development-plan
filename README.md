# Artist Development — The Growth Plan

A standalone interactive 12-month artist development plan for Germany. Open `index.html` in a browser. It works offline and needs no installation, backend, or external libraries.

Seven chapters cover the strategy, cumulative advertising and fan projections, a city playbook, quarterly roadmap, event economics, campaign performance and the six-month investment review. Use the chapter links, Previous/Next buttons, or left/right arrow keys. The original source text is available through “Read original plan”.

## Model

The illustrative release schedule is 2 releases per month, with 3 in months 6 and 12 (26 total). Default ads are €200 per release. The source assumes 100–200 acquired fans per release; the simulator starts at the midpoint, 150. It permits overlap and monthly attrition. Estimates are hypothetical, with no organic growth or revenue forecast. Budget and acquisition assumptions can be changed independently because no measured conversion relationship is provided.

The source’s month-nine upper fan estimate of 3,900 is corrected to 3,800 (19 × 200). Roadmap engaged-fan and city-listener targets measure different things from cumulative acquisitions. Advertising excludes production and other operating costs.

## GitHub Pages

Serve the `main` branch from `/ (root)` under repository Settings → Pages. All application code is embedded in `index.html`; `app.js`, `style.css` and `source.js` are editable source files. Run `python build.py` after changing those files to regenerate the standalone page.

This site has no tracking, analytics or data collection. Interactive selections are temporary and reset when reloaded.
