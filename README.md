# B2B Trend Scout

Daily B2B trend scouting radar: Google Trends RSS + industry news → demand signals → market screening → HTML report + optional Feishu/Wecom push.

Inspired by [Codex auto-product-selection workflow](https://mp.weixin.qq.com/s/yW62CUr3XGExt7AGh7LVzQ), adapted for B2B foreign-trade scenarios.

## What It Does

Discovers **verifiable B2B purchasing demand clues** from global trend news — not "hot sellers", but policy-driven, infrastructure-driven, and safety-driven procurement signals.

### 6-Step Workflow

1. **Fetch Trend Signals** — Google Trends RSS + multi-search-engine industry keywords
2. **Filter Noise** — Remove politics/gossip/sports, retain policy/infrastructure/safety/supply-chain signals
3. **Generate B2B Demand Hypotheses** — Convert signals to 6-element hypotheses (signal/keyword/industry/motive/category/duration)
4. **Market Screening** — Firecrawl search + multi-search-engine + competitor scraping + market-researcher deep dive
5. **Score & Rank** — 100-point scoring (6 dimensions), keep only Top 5
6. **Report & Push** — HTML report + optional Feishu/Wecom webhook

### 100-Point Scoring System

| Dimension | Max | What It Measures |
|-----------|-----|------------------|
| Signal Strength | 20 | How strong is the trend trigger (policy/infrastructure/safety event) |
| Demand Certainty | 20 | Can you map the signal to a specific product purchase |
| Market Size | 20 | Is there evidence of real procurement volume |
| Competition Gap | 15 | Is there room for a new entrant |
| Entry Speed | 15 | How fast can you start selling (certification/barrier) |
| Duration | 10 | Will demand last (short/mid/long term) |

### Supported Markets

| Code | Market | Key B2B Sectors |
|------|--------|-----------------|
| US | United States | Infrastructure/EV/Manufacturing |
| GB | United Kingdom | Green energy/Construction |
| DE | Germany | Industry 4.0/Regulation |
| JP | Japan | Aging society/Robotics |
| AE | UAE | Construction/Energy |
| AU | Australia | Mining/Agriculture |
| SG | Singapore | Smart city/Logistics |
| IN | India | Infrastructure/Manufacturing |

### B2B Signal Types (vs C2C Hot Products)

| Signal Type | Example | B2B Demand |
|-------------|---------|------------|
| Policy/Regulation | EU Machinery Regulation 2023/1230 | CE certification equipment, safety components |
| Infrastructure | US grid upgrade bill | Power cable, transformer, conduit |
| Safety Event | Factory explosion | Explosion-proof equipment, safety sensors |
| Climate/Disaster | Heat wave | Industrial cooling, heat-resistant cable |
| Supply Chain | Tariff change | Alternative material, alternative origin |
| Industry Shift | EV adoption surge | Charging pile cable, battery connector |

## Quick Start

### Run Google Trends Fetcher

```bash
pip install requests beautifulsoup4 lxml
python scripts/fetch-google-trends.py --geo=US --verbose
```

### Full 6-Step Detection

Follow the SKILL.md workflow to run all 6 steps with AI + Firecrawl MCP + multi-search-engine.

## Companion Skills

| Skill | Use Together For |
|-------|------------------|
| [b2b-ai-visibility](https://github.com/o00003/b2b-ai-visibility) | Check competitor AI visibility tier — can you outrank them? |
| [b2b-seo-audit](https://github.com/o00003/b2b-seo-audit) | Assess target market SEO difficulty |
| multi-search-engine | Step 1 industry search + Step 4 cross-validation |
| market-researcher | Step 4d deep market analysis |

## Automation (Daily Run)

Use WorkBuddy's Automation feature:

```bash
automation_update mode="create" name="每日B2B趋势选品" scheduleType="recurring" rrule="FREQ=DAILY;BYHOUR=8;BYMINUTE=0"
```

**Recommend: Run manually 3-5 days first, then enable automation.**

## License

MIT
