<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.svg" />
    <img alt="Terminal Header" src=".github/assets/banner-dark.svg" width="100%" />
  </picture>

  <p>
    <img src="https://img.shields.io/badge/Python-3.x_StdLib-00FF41?style=for-the-badge&logo=python&logoColor=white&labelColor=0D1117" alt="Python" />
    <img src="https://img.shields.io/badge/Dependencies-Zero-00FF41?style=for-the-badge&labelColor=0D1117" alt="Zero Dependencies" />
    <img src="https://img.shields.io/badge/Network-Solana_Mainnet-00FF41?style=for-the-badge&logo=solana&logoColor=white&labelColor=0D1117" alt="Solana" />
  </p>

  <img src=".github/assets/repo-stats.svg" alt="Repo Stats Card" />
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
  <sub><b>Obiwan Obibo</b> · <a href="https://github.com">@Obi1Web3</a> · <a href="https://github.io">Portfolio</a></sub>
</div>


## Demo Video
- **Live Walkthrough:** https://youtu.be/6YOZ8Es8xbQ

