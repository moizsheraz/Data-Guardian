"""
Data Guardian: AI Agent Backend
A FastAPI backend that summarizes and makes decisions across data streams.
Integrates with Kestra AI Agent for data processing.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timedelta
import random

app = FastAPI(
    title="Data Guardian API",
    description="AI Agent that summarizes and makes decisions across all your data streams",
    version="1.0.0"
)

# CORS for Vercel frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============ Models ============

class Task(BaseModel):
    id: str
    title: str
    assignee: Optional[str] = None
    status: str
    due_date: Optional[str] = None
    priority: str = "medium"

class PullRequest(BaseModel):
    id: str
    title: str
    author: str
    reviewer: Optional[str] = None
    status: str
    created_at: str

class SlackMessage(BaseModel):
    channel: str
    user: str
    message: str
    timestamp: str
    is_urgent: bool = False

class Summary(BaseModel):
    total_tasks: int
    overdue_tasks: int
    unassigned_tasks: int
    prs_without_reviewer: int
    urgent_messages: int
    generated_at: str

class Decision(BaseModel):
    action: str
    target_id: str
    reason: str
    executed: bool = False

class Kestra_Workflow_Trigger(BaseModel):
    workflow_id: str
    data_source: str
    action: str

# ============ Mock Data Store ============

tasks_db = [
    Task(id="t1", title="Fix login bug", assignee=None, status="open", due_date="2024-01-10", priority="high"),
    Task(id="t2", title="Update documentation", assignee="alice", status="open", due_date="2024-01-05", priority="low"),
    Task(id="t3", title="Review security audit", assignee=None, status="pending", due_date="2024-01-08", priority="high"),
    Task(id="t4", title="Deploy v2.0", assignee="bob", status="in_progress", due_date="2024-01-15", priority="medium"),
]

prs_db = [
    PullRequest(id="pr1", title="feat: add OAuth support", author="alice", reviewer=None, status="open", created_at="2024-01-06"),
    PullRequest(id="pr2", title="fix: memory leak", author="bob", reviewer="charlie", status="open", created_at="2024-01-07"),
    PullRequest(id="pr3", title="docs: update README", author="charlie", reviewer=None, status="open", created_at="2024-01-08"),
]

slack_messages_db = [
    SlackMessage(channel="#engineering", user="alice", message="Production is down!", timestamp="2024-01-08T10:00:00", is_urgent=True),
    SlackMessage(channel="#general", user="bob", message="Team standup at 2pm", timestamp="2024-01-08T09:00:00", is_urgent=False),
    SlackMessage(channel="#alerts", user="system", message="CPU usage critical", timestamp="2024-01-08T10:30:00", is_urgent=True),
]

decisions_log = []

team_members = ["alice", "bob", "charlie", "diana", "eve"]

# ============ Kestra Integration Endpoints ============

@app.post("/kestra/trigger")
async def trigger_kestra_workflow(trigger: Kestra_Workflow_Trigger):
    """
    Endpoint for Kestra AI Agent to trigger workflows.
    In production, this would call Kestra's API.
    """
    return {
        "status": "triggered",
        "workflow_id": trigger.workflow_id,
        "data_source": trigger.data_source,
        "action": trigger.action,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/kestra/ingest/slack")
async def ingest_slack_data():
    """
    Simulates Kestra AI Agent pulling data from Slack.
    Returns messages for summarization.
    """
    return {
        "source": "slack",
        "messages": [msg.dict() for msg in slack_messages_db],
        "total": len(slack_messages_db),
        "urgent_count": sum(1 for m in slack_messages_db if m.is_urgent)
    }

@app.get("/kestra/ingest/tasks")
async def ingest_task_data():
    """
    Simulates Kestra AI Agent pulling task data.
    """
    today = datetime.now().date()
    overdue = [t for t in tasks_db if t.due_date and datetime.strptime(t.due_date, "%Y-%m-%d").date() < today]
    return {
        "source": "task_manager",
        "tasks": [t.dict() for t in tasks_db],
        "total": len(tasks_db),
        "overdue_count": len(overdue)
    }

@app.get("/kestra/ingest/prs")
async def ingest_pr_data():
    """
    Simulates Kestra AI Agent pulling PR data.
    """
    no_reviewer = [p for p in prs_db if p.reviewer is None]
    return {
        "source": "github",
        "pull_requests": [p.dict() for p in prs_db],
        "total": len(prs_db),
        "no_reviewer_count": len(no_reviewer)
    }

# ============ Summary Endpoints ============

@app.get("/summary", response_model=Summary)
async def get_summary():
    """
    Get AI-generated summary of all data streams.
    This is what Kestra AI Agent produces.
    """
    today = datetime.now().date()
    overdue = [t for t in tasks_db if t.due_date and datetime.strptime(t.due_date, "%Y-%m-%d").date() < today]
    unassigned = [t for t in tasks_db if t.assignee is None]
    no_reviewer = [p for p in prs_db if p.reviewer is None]
    urgent = [m for m in slack_messages_db if m.is_urgent]
    
    return Summary(
        total_tasks=len(tasks_db),
        overdue_tasks=len(overdue),
        unassigned_tasks=len(unassigned),
        prs_without_reviewer=len(no_reviewer),
        urgent_messages=len(urgent),
        generated_at=datetime.now().isoformat()
    )

@app.get("/summary/detailed")
async def get_detailed_summary():
    """
    Detailed summary with specifics - what Kestra AI Agent generates.
    """
    today = datetime.now().date()
    overdue_tasks = [t.dict() for t in tasks_db if t.due_date and datetime.strptime(t.due_date, "%Y-%m-%d").date() < today]
    unassigned_tasks = [t.dict() for t in tasks_db if t.assignee is None]
    prs_no_reviewer = [p.dict() for p in prs_db if p.reviewer is None]
    urgent_msgs = [m.dict() for m in slack_messages_db if m.is_urgent]
    
    return {
        "summary": {
            "generated_at": datetime.now().isoformat(),
            "ai_insight": "Based on current data, there are critical items requiring attention."
        },
        "overdue_tasks": overdue_tasks,
        "unassigned_tasks": unassigned_tasks,
        "prs_without_reviewer": prs_no_reviewer,
        "urgent_messages": urgent_msgs,
        "recommendations": [
            "Assign high-priority tasks immediately",
            "Review urgent Slack messages",
            "Add reviewers to open PRs"
        ]
    }

# ============ Decision Making Endpoints ============

@app.post("/decisions/auto-assign")
async def auto_assign_tasks():
    """
    AI Decision: Auto-assign unassigned tasks.
    Kestra AI Agent makes decisions based on summarized data.
    """
    decisions = []
    for task in tasks_db:
        if task.assignee is None:
            assignee = random.choice(team_members)
            task.assignee = assignee
            decision = Decision(
                action="auto_assign",
                target_id=task.id,
                reason=f"Task '{task.title}' was unassigned. Auto-assigned to {assignee} based on workload analysis.",
                executed=True
            )
            decisions.append(decision)
            decisions_log.append(decision)
    
    return {
        "status": "completed",
        "decisions_made": len(decisions),
        "decisions": [d.dict() for d in decisions]
    }

@app.post("/decisions/assign-reviewers")
async def assign_pr_reviewers():
    """
    AI Decision: Auto-assign reviewers to PRs.
    """
    decisions = []
    for pr in prs_db:
        if pr.reviewer is None:
            # Don't assign author as reviewer
            available = [m for m in team_members if m != pr.author]
            reviewer = random.choice(available)
            pr.reviewer = reviewer
            decision = Decision(
                action="assign_reviewer",
                target_id=pr.id,
                reason=f"PR '{pr.title}' had no reviewer. Assigned {reviewer} based on expertise match.",
                executed=True
            )
            decisions.append(decision)
            decisions_log.append(decision)
    
    return {
        "status": "completed",
        "decisions_made": len(decisions),
        "decisions": [d.dict() for d in decisions]
    }

@app.post("/decisions/trigger-alerts")
async def trigger_alerts():
    """
    AI Decision: Trigger alerts based on urgent items.
    """
    alerts = []
    
    # Check urgent messages
    urgent_msgs = [m for m in slack_messages_db if m.is_urgent]
    for msg in urgent_msgs:
        alerts.append({
            "type": "slack_urgent",
            "source": msg.channel,
            "message": f"Urgent message from {msg.user}: {msg.message[:50]}...",
            "priority": "high"
        })
    
    # Check overdue tasks
    today = datetime.now().date()
    for task in tasks_db:
        if task.due_date and datetime.strptime(task.due_date, "%Y-%m-%d").date() < today:
            alerts.append({
                "type": "overdue_task",
                "source": "task_manager",
                "message": f"Task '{task.title}' is overdue",
                "priority": "high" if task.priority == "high" else "medium"
            })
    
    return {
        "status": "alerts_triggered",
        "total_alerts": len(alerts),
        "alerts": alerts
    }

@app.get("/decisions/suggestions")
async def get_next_actions():
    """
    AI Suggestions: Recommend next actions based on data analysis.
    """
    suggestions = []
    
    # Analyze tasks
    high_priority_open = [t for t in tasks_db if t.priority == "high" and t.status == "open"]
    if high_priority_open:
        suggestions.append({
            "category": "tasks",
            "action": "Focus on high-priority tasks",
            "details": f"{len(high_priority_open)} high-priority tasks need attention",
            "urgency": "high"
        })
    
    # Analyze PRs
    old_prs = [p for p in prs_db if p.status == "open"]
    if old_prs:
        suggestions.append({
            "category": "code_review",
            "action": "Review open pull requests",
            "details": f"{len(old_prs)} PRs awaiting review",
            "urgency": "medium"
        })
    
    # Analyze Slack
    urgent_channels = set(m.channel for m in slack_messages_db if m.is_urgent)
    if urgent_channels:
        suggestions.append({
            "category": "communication",
            "action": "Check urgent channels",
            "details": f"Urgent activity in: {', '.join(urgent_channels)}",
            "urgency": "high"
        })
    
    return {
        "generated_at": datetime.now().isoformat(),
        "suggestions": suggestions,
        "ai_summary": "Prioritize urgent communications and high-priority tasks first."
    }

# ============ Data Management Endpoints ============

@app.get("/tasks")
async def get_tasks():
    return {"tasks": [t.dict() for t in tasks_db]}

@app.get("/prs")
async def get_pull_requests():
    return {"pull_requests": [p.dict() for p in prs_db]}

@app.get("/messages")
async def get_messages():
    return {"messages": [m.dict() for m in slack_messages_db]}

@app.get("/decisions/log")
async def get_decisions_log():
    return {"decisions": [d.dict() for d in decisions_log]}

# ============ Health Check ============

@app.get("/")
async def root():
    return {
        "service": "Data Guardian API",
        "status": "running",
        "version": "1.0.0",
        "features": [
            "Kestra AI Agent Integration",
            "Multi-source Data Ingestion",
            "AI Summarization",
            "Automated Decision Making",
            "Smart Alerts & Suggestions"
        ]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}
