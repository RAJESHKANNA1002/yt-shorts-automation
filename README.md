# YouTube Shorts Autonomous Engine

**Level 3 Semi-Autonomous System** — Daily video generation, posting, analytics, and self-optimization via PR gate.

## 🎯 Niche
Finance hacks (change in `config/niche.json`)

## 📊 Live Dashboard
https://RAJESHKANNA1002.github.io/yt-shorts-automation/

## 🔄 Daily Flow (11 AM UTC)
1. Generate script using finance hook templates
2. Create voiceover (ElevenLabs)
3. Fetch stock footage (Pexels)
4. Assemble video (FFmpeg)
5. Upload to YouTube Shorts
6. Sync analytics (YouTube Analytics API)
7. Analyze performance → propose optimizations via PR
8. Update dashboard data

## 🛡️ PR Gate (Your Control)
- Bot creates PR with proposed changes (hooks, topics, weights)
- You review & merge in GitHub UI
- Next daily run uses merged changes automatically

## 🔐 Required GitHub Secrets
| Secret | Source |
|--------|--------|
| `GROQ_KEY` | console.groq.com |
| `ELEVENLABS_KEY` | elevenlabs.io |
| `PEXELS_KEY` | pexels.com/api |
| `YOUTUBE_REFRESH_TOKEN` | Run `scripts/get_token.py` once |

## 🚀 Quick Start
1. Create private repo `yt-shorts-automation`
2. Push all files
3. Enable GitHub Pages (Settings → Pages → main branch)
4. Add 4 secrets above
5. Run workflow manually from Actions tab
6. Dashboard live at `https://RAJESHKANNA1002.github.io/yt-shorts-automation/`

## 📁 Key Files
- `src/main.py` — Core pipeline
- `config/prompts.json` — Hook templates (bot modifies via PR)
- `data/timeline.json` — Single source of truth for dashboard
- `index.html` — Dashboard UI (Chart.js, no build step)