<div align="center">

[![Typing SVG](https://demolab.com)](https://github.com)

[![Python CI](https://github.com)](https://github.com)
[![Zero Dependencies](https://shields.io)](#)
[![Superteam Earn](https://shields.io)](https://superteam.fun)

**Zero-dependency CoinGecko  Solana Long-Tail Token Discovery & On-Chain SPL Risk Scanner**

</div>

---

## Overview

`sol-longtail-radar` combines **CoinGecko market & platform metadata** with **live Solana Mainnet JSON-RPC inspection** to surface high-turnover long-tail Solana tokens (`$500K  $150M` market cap) while filtering out hidden SPL contract risks (`ACTIVE_MINT_AUTHORITY` and `ACTIVE_FREEZE_AUTHORITY`).

- **Zero External Dependencies:** Built purely on Python 3 standard library (`urllib`, `json`, `argparse`, `unittest`) for instant execution on lightweight machines and CI runners.
- **Dual Output Artifacts:** Generates machine-readable `output/longtail_scan.json` for trading/research agents and a dark-mode visual dashboard at `output/longtail_report.html`.

---

## Architecture

```mermaid
flowchart LR
    CG[CoinGecko API\n/coins/markets & /coins/list] --> Filter[Long-Tail Filter\nMCap $500k-$150M & Vol Turnover]
    Filter --> RPC[Solana Mainnet RPC\ngetAccountInfo jsonParsed]
    RPC --> Scorer[Composite Safety & Momentum Scorer\n0 - 100 Score]
    Scorer --> JSON[output/longtail_scan.json]
    Scorer --> HTML[output/longtail_report.html]
```

---

## Quickstart

```bash
# 1. Run unit tests
python -m unittest discover -s tests -v

# 2. Run a live CoinGecko x Solana long-tail scan (top 12 candidates)
python src/scanner.py --max-mcap 150000000 --min-vol 250000 --top 12
```

*(Optional)* Set `COINGECKO_DEMO_API_KEY` in your environment for higher CoinGecko rate limits.

---

## Sample Live Output

```text
- ZETA     | Score: 100/100 | MCap: \$ 46,509,203 | Vol: \$115,084,836 | LONGTAIL_MCAP_SWEET_SPOT, HIGH_TURNOVER_2.47x, MINT_REVOKED, FREEZE_REVOKED
- WIF      | Score: 100/100 | MCap: \(111,364,420 \vert{} Vol:\) 17,070,788 | LONGTAIL_MCAP_SWEET_SPOT, HIGH_TURNOVER_0.15x, MINT_REVOKED, FREEZE_REVOKED
- DOOD     | Score: 100/100 | MCap: \(9,003,009 \vert{} Vol:\) 14,549,683 | LONGTAIL_MCAP_SWEET_SPOT, HIGH_TURNOVER_1.62x, MOMENTUM_+10.3%, MINT_REVOKED, FREEZE_REVOKED
```

---

## Author

- **Obiwan Obibo** (`@Obi1Web3`)  [Portfolio](https://github.io)  [GitHub](https://github.com)
