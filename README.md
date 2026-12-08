# Doomsday Ready (Streamlit)

An unofficial, fan-made prep app for **Avengers: Doomsday** (US release 18 Dec 2026).

## Run it
```bash
pip install -r requirements.txt
streamlit run app.py
```
Opens at http://localhost:8501. Needs internet the first time for Google Fonts and Three.js.

## Pages
- **Command Deck**: 3D particle portal with orbiting reality rings, live countdown, readiness ring, news ticker, priority matrix and tier sunburst.
- **Roadmap**: animated energy route through 23 titles. A comet travels node to node and the briefing panel scans in with score breakdown, reasons, characters and spoiler-shielded intel.
- **Hero Files**: 35 holographic cards with 3D tilt, foil shimmer and spinning borders. Tap to flip to that character's homework.
- **Multiverse**: auto-rotating 3D map of Earth-616, Earth-828, Earth-10005, the TVA and Doom.
- **Prediction Lab**: terminal-typed confirmed intel plus animated probability gauges (editorial estimates).
- **Mission Planner**: hours slider, watched checklist (saved to watched.json), evening schedule chart, plan download.

## Your images
See `assets/README.md`. Add a logo and character portraits you have the rights to use; the app swaps them in automatically.

## Edit the data
Everything lives in `data.py`: titles, scores, characters, predictions and sources.
