<p align="center">
  <img src="https://raw.githubusercontent.com/Anuragluck/Anuragluck/main/photo_2026-10-07_01-21-14.jpg" alt="Two pixelated hands reaching through a PROJECT.EXE window" width="100%" /><br />
  <img src="./assets/identity.svg" alt="Anurag Tiwari · AI systems, applied ML and open source" width="100%" />
</p>

<p align="center">
  <b>Electronics &amp; Communication Engineering · BIT Mesra · Class of 2028</b><br />
  <a href="https://www.linkedin.com/in/anurag-tiwari-ai/"><b>LinkedIn ↗</b></a> &nbsp; · &nbsp;
  <a href="https://leetcode.com/u/Anuragluck24/"><b>LeetCode ↗</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/search?type=pullrequests&amp;q=is%3Apr+author%3AAnuragluck+repo%3Asympy%2Fsympy+repo%3Aapache%2Fnuttx+repo%3Aapache%2Fnuttx-apps"><b>Pull requests ↗</b></a>
</p>

I build tools that decide when an AI agent can act and when it needs to ask. Two questions behind my recent work are **“Can this agent spend my money?”** and **“Does this patch break a rule we agreed on?”**

<img src="./assets/upstream.svg" width="100%" alt="01 · Open source" />

In **Apache NuttX**, a failed write could turn `ABCDEF` into `ABABCDEF`. My fix keeps only the unwritten bytes for the retry. In **SymPy**, I work on exact geometry and symbolic integration.

<!-- prs:start -->

| Merged · 02 | Change |
| :--- | :--- |
| **[Apache NuttX #24113](https://github.com/apache/nuttx/pull/24113)** | Prevent duplicate bytes when `fflush()` retries a partial write |
| **[SymPy #31896](https://github.com/sympy/sympy/pull/31896)** | Compare squared distances to keep closest and farthest point searches exact |

| In review · 04 | Change |
| :--- | :--- |
| **[SymPy #32022](https://github.com/sympy/sympy/pull/32022)** | Preserve the correct center and orientation when scaling a regular polygon |
| **[SymPy #32015](https://github.com/sympy/sympy/pull/32015)** | Fix affine rank for points with tiny exact coordinates |
| **[Apache NuttX Apps #4473](https://github.com/apache/nuttx-apps/pull/4473)** | Test that a failed flush delivers each byte exactly once on retry |
| **[SymPy #31914](https://github.com/sympy/sympy/pull/31914)** | Simplify symbolic integration by solving for coefficients in smaller algebraic fields |

<!-- prs:end -->

<img src="./assets/projects.svg" width="100%" alt="02 · Selected work" />

<table>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/LEASH-Spending-Firewall-for-AI-agents"><img src="./assets/leash.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/LEASH-Spending-Firewall-for-AI-agents">Leash ↗</a></b> &nbsp; <sub>PayPal AI Hackathon · 2026</sub><br />Checks an agent’s cart against signed spending limits before PayPal sees a payment. It can approve, block, or ask a person to decide.<br /><code>MCP</code> <code>FastAPI</code> <code>XGBoost</code> <code>PayPal</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/SpecFirewall"><img src="./assets/spec.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/SpecFirewall">SpecFirewall ↗</a></b> &nbsp; <sub>Atlassian Codegeist · 2026</sub><br />Turns architecture decisions in Confluence into Bitbucket merge checks. Each finding points to the offending line and quotes the rule it breaks.<br /><code>Forge</code> <code>Jira</code> <code>MCP</code> <code>PostgreSQL</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/Ai-Hedge-Fund"><img src="./assets/fund.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/Ai-Hedge-Fund">AI Hedge Fund ↗</a></b> &nbsp; <sub>Simulation</sub><br />Combines stock research, news analysis and order limits. I compared strategies across 156 monthly decisions in a <a href="https://github.com/Anuragluck/Ai-Hedge-Fund/blob/main/results/2026-12-16/tournament/README.md">walk-forward study</a>.<br /><code>Python</code> <code>LangGraph</code> <code>Backtesting</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/SentinelOps"><img src="./assets/ops.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/SentinelOps">SentinelOps ↗</a></b> &nbsp; <sub>Cloud triage prototype</sub><br />Searches runbooks to explain an alert, cites the evidence and checks proposed commands against a safety policy. Optional cloud integrations add telemetry.<br /><code>Google ADK</code> <code>BigQuery</code> <code>BM25</code> <code>FastAPI</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/Customer-churn-analytics-platform.."><img src="./assets/churn.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/Customer-churn-analytics-platform..">Customer Churn Detection ↗</a></b><br />Compared two models on 7,043 telecom records. XGBoost was more accurate, but logistic regression caught more churners. The app explains individual predictions with SHAP.<br /><code>XGBoost</code> <code>SHAP</code> <code>PostgreSQL</code> <code>Streamlit</code></td>
  </tr>
</table>

<img src="./assets/tools.svg" width="100%" alt="03 · Toolkit" />

**Languages** &nbsp; `Python` `C` `C++` `SQL` `TypeScript`<br />
**Agents & retrieval** &nbsp; `LangGraph` `MCP` `Google ADK` `BM25` `pgvector`<br />
**Machine learning** &nbsp; `scikit-learn` `XGBoost` `SHAP` `pandas` `NumPy`<br />
**Apps & infrastructure** &nbsp; `FastAPI` `React` `PostgreSQL` `Docker` `GitHub Actions`

<!-- leetcode:start -->

<a href="https://leetcode.com/u/Anuragluck24/"><img src="./assets/leetcode.svg" width="100%" alt="LeetCode · 438 solved · 160 easy · 245 medium · 33 hard" /></a>

<!-- leetcode:end -->
