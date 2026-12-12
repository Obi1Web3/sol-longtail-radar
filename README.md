<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://=rect&color=0:0D1117,100:00FF41&height=120&section=header&text=SOL-LONGTAIL-RADAR&fontSize=36&fontColor=FFFFFF&fontAlignY=50&desc=root%40obi1web3%3A~%24%20.%2Fscan_mainnet.py&descAlignY=75&descSize=16" />
    <source media="(prefers-color-scheme: light)" srcset="https://=rect&color=0:F6F8FA,100:0969DA&height=120&section=header&text=SOL-LONGTAIL-RADAR&fontSize=36&fontColor=0D1117&fontAlignY=50&desc=root%40obi1web3%3A~%24%20.%2Fscan_mainnet.py&descAlignY=75&descSize=16" />
    <img alt="Terminal Header" src="https://=rect&color=0:0D1117,100:00FF41&height=120&section=header&text=SOL-LONGTAIL-RADAR&fontSize=36&fontColor=FFFFFF&fontAlignY=50&desc=root%40obi1web3%3A~%24%20.%2Fscan_mainnet.py&descAlignY=75&descSize=16" width="100%" />
  </picture>

  <img src="https://=Fira+Code&weight=600&size=18&pause=1000&color=00FF41&center=true&vCenter=true&width=650&lines=Zero-Dependency+Solana+Token+Discovery;Live+Mainnet+SPL+Mint+%26+Freeze+Inspection;Machine-Readable+JSON+%2B+Dark+HTML+Reports" alt="Typing SVG" />

  <p>
    <img src="https://img.shields.io/badge/Python-3.x_StdLib-00FF41?style=for-the-badge&logo=python&logoColor=white&labelColor=0D1117" alt="Python" />
    <img src="https://img.shields.io/badge/Dependencies-Zero-00FF41?style=for-the-badge&labelColor=0D1117" alt="Zero Dependencies" />
    <img src="https://img.shields.io/badge/Network-Solana_Mainnet-00FF41?style=for-the-badge&logo=solana&logoColor=white&labelColor=0D1117" alt="Solana" />
  </p>

  <a href="https://github.com/Obi1Web3/sol-longtail-radar">
    <img src="https://=Obi1Web3&repo=sol-longtail-radar&theme=matrix&border_color=00FF41" alt="Repo Card" />
  </a>
</div>

---

### `root@obi1web3:~$ cat overview.md`
**sol-longtail-radar** pairs **CoinGecko market data** with live **Solana Mainnet JSON-RPC** inspection to surface high-turnover tokens (``–`` market cap) while filtering out active mint and freeze risks.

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
  <sub><b>Obiwan Obibo</b> · <a href="https://github.com/Obi1Web3">@Obi1Web3</a> · <a href="https://obi1web3.github.io">Portfolio</a></sub>
</div>
