<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://vercel.app" />
    <source media="(prefers-color-scheme: light)" srcset="https://vercel.app" />
    <img alt="Terminal Header" src="https://vercel.app" width="100%" />
  </picture>

  <img src="https://demolab.com" alt="Typing SVG" />

  <p>
    <img src="https://shields.io" alt="Python" />
    <img src="https://shields.io" alt="Zero Dependencies" />
    <img src="https://shields.io" alt="Solana" />
  </p>

  <a href="https://github.com/Obi1Web3/sol-longtail-radar">
    <img src="https://vercel.app" alt="Repo Card" />
  </a>
</div>

---

### `root@obi1web3:~$ cat overview.md`
**sol-longtail-radar** pairs **CoinGecko market data** with live **Solana Mainnet JSON-RPC** inspection to surface high-turnover tokens (`$500K`–`$150M` market cap) while filtering out active mint and freeze risks.

* **Zero External Dependencies:** Runs strictly on Python 3 standard libraries (`urllib`, `json`, `argparse`, `unittest`).
* **Dual Output Artifacts:** Generates `output/longtail_scan.json` for automated pipelines and a dark-mode report at `output/longtail_report.html`.

<details>
<summary><b>[+] EXPAND SYSTEM ARCHITECTURE</b></summary>

```mermaid
flowchart LR
    CG[CoinGecko API] --> Filter[Long-Tail Filter]
    Filter --> RPC[Solana Mainnet RPC]
    RPC --> Scorer[Safety & Momentum Scorer]
    Scorer --> JSON[longtail_scan.json]
    Scorer --> HTML[longtail_report.html]
```

</details>

<details>
<summary><b>[+] EXPAND QUICKSTART CLI</b></summary>

```bash
# Run unit tests
python -m unittest discover -s tests -v

# Execute live scan
python src/scanner.py --max-mcap 150000000 --min-vol 250000 --top 12
```

</details>

---

<div align="center">
  <sub><b>Obiwan Obibo</b> · <a href="https://github.com/Obi1Web3">@Obi1Web3</a> · <a href="https://github.io">Portfolio</a></sub>
</div>
