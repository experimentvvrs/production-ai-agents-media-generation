import os, time, base64, statistics, urllib.request, json
ENDPOINT_URL = "http://89.169." + "127.12:8000/v1/images/generations"
API_KEY = os.getenv("NEBIUS_API_KEY", "EMPTY")
prompts = [
    "Clean flat vector study flashcard diagram explaining Amazon VPC subnets, public vs private routing, labeled boxes, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining AWS S3 storage classes and lifecycle rules, clear icons and labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining IAM roles, policies, and least privilege security, clear labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining Kubernetes pods, services, and ingress traffic flow, labeled architecture, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining Docker container image layers vs running containers, clean labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining Load Balancer health checks and auto scaling groups, clean arrows and labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining DNS resolution steps from client to authoritative server, numbered steps, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining TLS HTTPS handshake and encryption keys, clean icons and labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining CI/CD pipeline stages build test deploy, clean flowchart labels, minimalist tech illustration",
    "Clean flat vector study flashcard diagram explaining CloudWatch metrics, logs, and automated alarms, clean dashboard icons, minimalist tech illustration",
]
os.makedirs("hw1_assets", exist_ok=True)
times = []
for i, prompt in enumerate(prompts, start=1):
    payload = json.dumps({"prompt": prompt, "size": "1024x1024", "response_format": "b64_json", "seed": 42 + i}).encode("utf-8")
    req = urllib.request.Request(ENDPOINT_URL, data=payload, headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    dt = time.perf_counter() - t0
    times.append(dt)
    with open(f"hw1_assets/card_{i:02d}.png", "wb") as f:
        f.write(base64.b64decode(data["data"][0]["b64_json"]))
    print(f"Asset {i:02d}/10 saved in {dt:.2f} s")
print("\n--- SUMMARY ---")
print("All times (s):", [round(t, 2) for t in times])
print(f"Median generation time (s): {statistics.median(times):.2f}")
print(f"Mean generation time (s): {statistics.mean(times):.2f}")
