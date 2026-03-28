from fastapi.responses import HTMLResponse
from fastapi import FastAPI
import boto3

app = FastAPI()
@app.get("/ui", response_class=HTMLResponse)
def ui():
    with open("index.html") as f:
        return f.read()
@app.get("/")
def home():
    return {"message": "AI DevOps Copilot Running 🚀"}

@app.get("/logs")
def get_logs():
    client = boto3.client('logs', region_name='eu-north-1')
    response = client.describe_log_groups(limit=5)
    return response

@app.get("/analyze")
def analyze_logs():
    client = boto3.client('logs', region_name='eu-north-1')

    streams = client.describe_log_streams(
        logGroupName='my-test-logs'
    )

    if not streams['logStreams']:
        return {"message": "No streams found"}

    stream_name = streams['logStreams'][0]['logStreamName']

    events = client.get_log_events(
        logGroupName='my-test-logs',
        logStreamName=stream_name,
        limit=5
    )

    logs = [event['message'] for event in events['events']]

    results = []

    for log in logs:
        if "error" in log.lower():
            results.append({
                "log": log,
                "issue": "Error detected",
                "suggestion": "Check logs or scale system"
            })
        elif "cpu" in log.lower():
            results.append({
                "log": log,
                "issue": "High CPU usage",
                "suggestion": "Scale EC2 or optimize workload"
            })
        else:
            results.append({
                "log": log,
                "issue": "Unknown",
                "suggestion": "Investigate further"
            })

    return {"analysis": results}
