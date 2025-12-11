# 🌟 Data Guardian: AI Agent Backend

**AI Agent that summarizes and makes decisions across all your data streams.**

## 🏆 Hackathon Awards Targeted
- **Wakanda Data (Kestra)** - AI Agent summarization + decision making
- **Stormbreaker (Vercel)** - Deployed on Vercel
- **CodeRabbit** - PR reviews enabled

## 🔧 Features

### Data Ingestion
- Slack messages (urgent flags, channels)
- Tasks (assignees, due dates, priorities)
- Pull Requests (reviewers, status)

### AI Summarization (Kestra AI Agent)
- Daily summaries of all data streams
- Overdue task detection
- PRs without reviewers
- Urgent message flagging

### Automated Decision Making
- Auto-assign unassigned tasks
- Auto-assign PR reviewers
- Trigger alerts for urgent items
- Smart next-action suggestions

## 🚀 Quick Start

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload

# API docs available at
http://localhost:8000/docs
```

### Deploy to Vercel
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

## 📡 API Endpoints

### Kestra Integration
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/kestra/trigger` | POST | Trigger Kestra workflow |
| `/kestra/ingest/slack` | GET | Pull Slack data |
| `/kestra/ingest/tasks` | GET | Pull task data |
| `/kestra/ingest/prs` | GET | Pull PR data |

### Summaries
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/summary` | GET | Quick summary stats |
| `/summary/detailed` | GET | Full summary with items |

### Decision Making
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/decisions/auto-assign` | POST | Auto-assign tasks |
| `/decisions/assign-reviewers` | POST | Auto-assign PR reviewers |
| `/decisions/trigger-alerts` | POST | Trigger alerts |
| `/decisions/suggestions` | GET | Get AI suggestions |

### Data Access
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/tasks` | GET | List all tasks |
| `/prs` | GET | List all PRs |
| `/messages` | GET | List all messages |
| `/decisions/log` | GET | View decision history |

## 🔌 Kestra Workflow

The `kestra/data-guardian-workflow.yml` file contains the Kestra workflow that:
1. Ingests data from multiple sources
2. Uses AI Agent to summarize data
3. Makes automated decisions
4. Executes actions via API

### Setup Kestra
```bash
# Start Kestra
docker run --pull=always --rm -it -p 8080:8080 kestra/kestra:latest server local

# Upload workflow
kestra flow namespace update data.guardian kestra/data-guardian-workflow.yml
```

## 🎯 Hackathon Requirements Coverage

### ✅ Cline CLI
- Built using Cline for autonomous AI coding
- Complete working automation tools

### ✅ Kestra AI Agent
- Uses Kestra's built-in AI Agent
- Summarizes data from Slack, tasks, PRs
- **BONUS**: Makes decisions based on summarized data

### ✅ Oumi (Optional)
- Can integrate Oumi for RL fine-tuning of decision models
- Data synthesis ready for training

### ✅ Vercel Deployment
- `vercel.json` configured
- Ready for standard Vercel deployment

### ✅ CodeRabbit
- Enable CodeRabbit on your repo
- PR reviews will show code quality suggestions

## 📁 Project Structure

```
data-guardian-backend/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── vercel.json         # Vercel config
├── Dockerfile          # Docker deployment
├── kestra/
│   └── data-guardian-workflow.yml  # Kestra AI Agent workflow
└── README.md
```

## 🧪 Test the API

```bash
# Get summary
curl http://localhost:8000/summary

# Auto-assign tasks
curl -X POST http://localhost:8000/decisions/auto-assign

# Get AI suggestions
curl http://localhost:8000/decisions/suggestions

# Trigger Kestra workflow
curl -X POST http://localhost:8000/kestra/trigger \
  -H "Content-Type: application/json" \
  -d '{"workflow_id": "data-guardian", "data_source": "all", "action": "summarize"}'
```

## 🎨 Frontend (React on Vercel)

Create a React dashboard to visualize:
- Summary cards
- Task list with auto-assign buttons
- PR review queue
- Alert notifications
- Decision history timeline

---

Built for the hackathon 🚀
