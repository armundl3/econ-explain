# Functional Specification

## 1. Capabilities
- Interactive question answering on macro/labor indicators
- Time-series trend summaries
- Report generation (daily/weekly)
- MCP consumable interfaces

## 2. Question Types
- Current state: "Where is inflation now?"
- Change analysis: "How has unemployment changed in 3 months?"
- Comparative: "How does wage growth compare to pre-2020?"
- Sector-specific: "What does hiring look like in software?"

## 3. Output Contract
Each answer should include:
- direct answer (2-6 bullets or short paragraph)
- key metrics with units
- timeframe used
- source citations
- confidence + caveats

## 4. Trend Tracking Rules (MVP)
- Compute MoM and YoY where applicable
- Label trend as `improving`, `stable`, or `deteriorating`
- Flag anomaly if change > configurable z-score threshold

## 5. Reports
- Daily brief: top 5 notable movements
- Weekly labor report: unemployment, payrolls, wages, participation, openings

## 6. Error Behaviors
- Missing data: respond with best available date + stale warning
- Source down: degrade gracefully and log incident
- Ambiguous query: ask targeted follow-up question
