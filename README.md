# 🐶 Datadog Observability & Automation

Welcome to the central repository for observability and automation. This project consolidates advanced Datadog Agent configurations, proactive synthetic tests, Infrastructure as Code (IaC) for dashboards and alerts, as well as custom Python scripts for governance and network troubleshooting.

---

## 📂 Repository Structure

Our architecture is divided into 5 main pillars:

```text
datadog-repo/
├── agent-configs/           # [Pillar 1] Local Datadog Agent Configurations (conf.d)
│   ├── network/             # Network integrations (TCP, HTTP, Ping, SNMP, NTP, TLS)
│   └── system/              # OS Health (Disk, Processes, Logs, Docker, OOM Kill)
├── synthetics/              # [Pillar 2] Proactive Monitoring (User Experience)
│   ├── api-tests/           # 16+ tests (REST, DNS, SSL, GraphQL, WebSockets, DBs)
│   └── browser-tests/       # Full UI Journeys (Login, Search, Modals, Responsive)
├── scripts/                 # [Pillar 3] Python Automation and API Interaction
│   ├── dns-trace/           # Advanced resolution tools (CNAME, DNSSEC, MX)
│   ├── integrations/        # External connections (AWS, GitHub, Jira, Redis, Port Scans)
│   └── management/          # Governance (Dashboard Backup, Downtimes, SLI/SLO)
├── IaC/                     # [Pillar 4] Infrastructure as Code (Observability as Code)
│   ├── dashboards/          # Visualization panels in JSON (Infra, APM, Cloud, Costs)
│   └── monitors/            # Alert definitions for critical events and anomalies
├── .github/workflows/       # [Pillar 5] Continuous Integration and Deployment (CI/CD)
├── .env.example             # Environment variables template
└── requirements.txt         # Global Python project dependencies
```

---

## 🚀 Local Environment Setup

To run the scripts from the `/scripts/` folder or manually interact with the Datadog API from your machine, follow the steps below:

### 1. Preparing the Environment (Python 3.10+)
It is highly recommended to use an isolated virtual environment:
```bash
python -m venv venv

# Activating on Linux/macOS:
source venv/bin/activate
# Activating on Windows:
venv\Scripts\activate
```

### 2. Installing Dependencies
Install the required packages, including `datadog-api-client` and network libraries:
```bash
pip install -r requirements.txt
```

### 3. Credentials Configuration
Never commit your real API keys. Copy the example file and configure your local variables:
```bash
cp .env.example .env
```
Open the `.env` file and insert your credentials generated in the Datadog dashboard (Organization Settings -> API/Application Keys). Before running any script, export them in your terminal:
```bash
export DD_SITE="datadoghq.com"
export DD_API_KEY="your_api_key"
export DD_APP_KEY="your_app_key"
```

---

## ⚙️ How to Use

### 🧑‍💻 Running Automation Scripts
Scripts in the `/scripts/` folder can be executed directly. Example of batch checking SSL certificate expiration:
```bash
python scripts/integrations/ssl_batch_monitor.py
```

### 🤖 Automation and CI/CD
This repository has *GitHub Actions* configured in the `.github/workflows/` folder to ensure observability integrity:
* **Code Validation (Linting):** Every YAML, JSON, and Python file is automatically tested for syntax errors during *Pull Requests*.
* **Datadog Synthetics CI:** Synthetic tests are triggered automatically to validate application health after deployments.
* **Automated Dashboard Deployment:** Upon merging into the `main` branch, the deployment script reads the files from `IaC/dashboards/` and updates the cloud dashboards automatically.

---

## 🛡️ Security & Best Practices

* **Do not expose keys:** Add `.env` to your `.gitignore` file.
* **Downtime Management:** Use the `scripts/management/mute_hosts_maintenance.py` script before performing scheduled maintenance on servers to prevent triggering false positives in Slack/PagerDuty.
* **Secure Tests:** Browser tests (`browser-tests`) that involve passwords use Datadog platform secure variables and are never stored in plain text within these JSON files.