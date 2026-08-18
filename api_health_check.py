import requests

base = "http://127.0.0.1:8000"

endpoints = [
    "/api/dashboard/home",
    "/api/notifications",
    "/api/notifications/count",
    "/api/audit-logs",
    "/api/dashboard/system-status",
    "/api/analytics/overview",
    "/api/analytics/providers",
    "/api/analytics/models",
    "/api/analytics/today",
    "/api/analytics/cost",
    "/api/analytics/daily",
    "/api/analytics/latency",
    "/api/analytics/tokens",
    "/api/chat-analytics/recent-chats",
    "/api/chat-analytics/recent-messages",
    "/api/chat-analytics/messages-per-chat",
    "/api/chat-analytics/top-chats",
    "/api/chat-analytics/overview",
]

print("=" * 70)
print("SOON AI ENTERPRISE API HEALTH CHECK")
print("=" * 70)

for endpoint in endpoints:
    try:
        r = requests.get(base + endpoint, timeout=10)
        print(f"{r.status_code:3}  {endpoint}")
    except Exception as e:
        print(f"ERR  {endpoint} -> {e}")

print("=" * 70)
