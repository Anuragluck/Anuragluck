<p align="center">
  <img src="https://raw.githubusercontent.com/Anuragluck/Anuragluck/main/photo_2026-10-07_01-21-14.jpg" alt="Two pixelated hands reaching through a PROJECT.EXE window" width="100%" /><br />
  <img src="./assets/steel-identity-security.svg" alt="Anurag Tiwari · Multi-agent systems, applied ML and AI security" width="100%" />
</p>

<p align="center">
  <b>Electronics &amp; Communication Engineering · BIT Mesra · Class of 2028</b><br />
  <a href="https://www.linkedin.com/in/anurag-tiwari-ai/"><b>LinkedIn</b></a> &nbsp; · &nbsp;
  <a href="https://leetcode.com/u/Anuragluck24/"><b>LeetCode</b></a>
</p>

<img src="./assets/steel-01-projects.svg" width="100%" alt="01 · Projects" />

<table>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/LEASH-Spending-Firewall-for-AI-agents"><img src="./assets/steel-leash.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/LEASH-Spending-Firewall-for-AI-agents">Leash</a></b> &nbsp; <sub>PayPal AI Hackathon · 2026</sub><br />Enforces signed spending limits on AI agent payments. Policy checks and anomaly detection determine which transactions need human approval before PayPal processes them.<br /><code>MCP</code> <code>FastAPI</code> <code>XGBoost</code> <code>PayPal</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/SpecFirewall"><img src="./assets/steel-spec.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/SpecFirewall">SpecFirewall</a></b> &nbsp; <sub>Atlassian Codegeist · 2026</sub><br />Converts architecture decision records in Confluence into automated Bitbucket merge checks. Each violation links a line of code to the exact rule it breaks.<br /><code>Forge</code> <code>Jira</code> <code>MCP</code> <code>PostgreSQL</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/Ai-Hedge-Fund"><img src="./assets/steel-fund.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/Ai-Hedge-Fund">AI Hedge Fund</a></b> &nbsp; <sub>Simulation</sub><br />Orchestrates stock research, news analysis and portfolio risk checks with LangGraph. A <a href="https://github.com/Anuragluck/Ai-Hedge-Fund/blob/main/results/2026-12-16/tournament/README.md">walk-forward backtest</a> compares strategies across 156 monthly decisions.<br /><code>Python</code> <code>LangGraph</code> <code>Backtesting</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/SentinelOps"><img src="./assets/steel-ops.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/SentinelOps">SentinelOps</a></b> &nbsp; <sub>Cloud triage prototype</sub><br />Combines runbook search with optional BigQuery telemetry to generate incident reports with citations. A policy engine checks each proposed command.<br /><code>Google ADK</code> <code>BigQuery</code> <code>BM25</code> <code>FastAPI</code></td>
  </tr>
  <tr>
    <td align="center" width="80"><a href="https://github.com/Anuragluck/Customer-churn-analytics-platform.."><img src="./assets/steel-churn.svg" alt="" width="54" /></a></td>
    <td><b><a href="https://github.com/Anuragluck/Customer-churn-analytics-platform..">Customer Churn Detection</a></b><br />Compares XGBoost and logistic regression on 7,043 telecom records. XGBoost led on accuracy, while logistic regression achieved higher churn recall. SHAP explains individual predictions.<br /><code>XGBoost</code> <code>SHAP</code> <code>PostgreSQL</code> <code>Streamlit</code></td>
  </tr>
</table>

<img src="./assets/steel-02-open-source.svg" width="100%" alt="02 · Open Source" />

<!-- prs:start -->

| Merged · 07 | Change |
| :--- | :--- |
| **[Apache NuttX #24427](https://github.com/apache/nuttx/pull/24427)** | libc\/stdio\: Distinguish partial read errors from EOF in fread\(\)\. |
| **[SymPy #32082](https://github.com/sympy/sympy/pull/32082)** | Scoped a NumPy dependency constraint to the TensorFlow CI job, preventing import-time `_tf_api_names` metadata failures during test collection while preserving other workflow environments. |
| **[Apache NuttX Apps #4473](https://github.com/apache/nuttx-apps/pull/4473)** | Added a `fopencookie()` regression test with a constrained write callback that injects `EAGAIN` after partial progress and verifies byte-exact delivery on retry. |
| **[SymPy #32022](https://github.com/sympy/sympy/pull/32022)** | Corrected `RegularPolygon.scale()` to transform the center around the reference point and preserve vertex traversal under negative uniform scaling through rotation adjustment. |
| **[SymPy #32015](https://github.com/sympy/sympy/pull/32015)** | Removed tolerance-based zero classification from `Point.affine_rank()` and normalized retained floating-point coordinates to exact rationals before matrix rank evaluation. |
| **[Apache NuttX #24113](https://github.com/apache/nuttx/pull/24113)** | Compacted the residual stdio buffer with `memmove()` and reset `fs_bufpos` after partial writes, preserving retry state across `fflush()` and `fclose()` failures. |
| **[SymPy #31896](https://github.com/sympy/sympy/pull/31896)** | Reworked sweep-line pruning and rotating-calipers comparisons to use exact squared distances, with symbolic tie handling and preservation of original point representations. |

| In review · 06 | Change |
| :--- | :--- |
| **[Apache NuttX #24670](https://github.com/apache/nuttx/pull/24670)** | libc\/pthread\: Isolate wakeups between barrier rounds\. |
| **[Apache NuttX #24622](https://github.com/apache/nuttx/pull/24622)** | libc\/pthread\: Add pthread_mutex_clocklock\(\) |
| **[SymPy #32121](https://github.com/sympy/sympy/pull/32121)** | stats\: Preserve evaluation hints in final doit calls for statistical functions |
| **[Apache NuttX Apps #4539](https://github.com/apache/nuttx-apps/pull/4539)** | testing\/libc\: Test fread\(\) retries after a partial read\. |
| **[SymPy #32068](https://github.com/sympy/sympy/pull/32068)** | Extracted shared coordinate normalization and affine-rank helpers for `Point.is_concyclic()`, eliminating intermediate floating-point roundoff during coplanarity checks and matrix reduction. |
| **[SymPy #31914](https://github.com/sympy/sympy/pull/31914)** | Introduced bounded algebraic-field selection in `heurisch` to solve coefficient systems over compact domains, retaining `EX` fallback when extension construction exceeds the degree limit. |

| Drafts · 03 | Change |
| :--- | :--- |
| **[Apache NuttX Apps #4602](https://github.com/apache/nuttx-apps/pull/4602)** | testing\/ostest\: Verify SIGEV_THREAD callback context and overlap |
| **[Apache NuttX Apps #4584](https://github.com/apache/nuttx-apps/pull/4584)** | testing\/ostest\: Check barrier reuse during signal delivery\. |
| **[Apache NuttX Apps #4569](https://github.com/apache/nuttx-apps/pull/4569)** | testing\/ostest\: Exercise pthread_mutex_clocklock\(\) |

<!-- prs:end -->

<img src="./assets/steel-03-toolkit.svg" width="100%" alt="03 · Toolkit" />

<table>
  <tr><td><b>Languages</b></td><td>Python · C · C++ · SQL · TypeScript</td></tr>
  <tr><td><b>AI agents &amp; retrieval</b></td><td>LangGraph · Google ADK · MCP · Hybrid search · BM25 · pgvector</td></tr>
  <tr><td><b>Machine learning</b></td><td>scikit-learn · XGBoost · SHAP · pandas · NumPy</td></tr>
  <tr><td><b>Systems &amp; testing</b></td><td>Apache NuttX · libc · SymPy · pytest · Regression testing</td></tr>
  <tr><td><b>Apps &amp; infrastructure</b></td><td>FastAPI · React · PostgreSQL · BigQuery · Docker · GitHub Actions</td></tr>
</table>

<!-- leetcode:start -->

<a href="https://leetcode.com/u/Anuragluck24/"><img src="./assets/steel-leetcode.svg" width="100%" alt="LeetCode · 438 solved · 160 easy · 245 medium · 33 hard" /></a>

<!-- leetcode:end -->
