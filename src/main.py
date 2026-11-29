import json
import os
import random
from datetime import datetime, timedelta

def load_config():
    with open("config/niche.json") as f:
        niche = json.load(f)
    with open("config/prompts.json") as f:
        prompts = json.load(f)
    return niche, prompts

def load_timeline():
    path = "data/timeline.json"
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {
        "stats": {"total_views": 0, "avg_retention": 0.0, "pending_prs": 0},
        "chart": {"labels": [], "views": []},
        "events": []
    }

def save_timeline(data):
    os.makedirs("data", exist_ok=True)
    with open("data/timeline.json", "w") as f:
        json.dump(data, f, indent=2)

def add_event(data, step, status="ok", details=None):
    event = {
        "time": datetime.utcnow().strftime("%H:%M:%S UTC"),
        "step": step,
        "status": status
    }
    if details:
        event.update(details)
    data["events"].insert(0, event)
    data["events"] = data["events"][:50]  # Keep last 50
    return data

def generate_script(prompts):
    hook = random.choice(prompts["hook_templates"])
    return {
        "hook": hook,
        "proof": f"Saved $247 last month using this exact method",
        "step1": "Open your banking app and find recurring charges",
        "step2": "Cancel 3 subscriptions you haven't used in 60 days",
        "step3": "Redirect that money to a high-yield savings account",
        "catch": "But don't cancel gym if you actually go",
        "cta": "Save this for later",
        "title": hook[:60],
        "tags": "finance,moneytips,budgeting,savings,shorts"
    }

def simulate_upload():
    return {"video_id": f"vid_{random.randint(10000,99999)}", "url": "https://youtube.com/shorts/..."}

def simulate_analytics():
    return {
        "views": random.randint(5000, 25000),
        "retention_3s": round(random.uniform(65.0, 85.0), 1),
        "ctr": round(random.uniform(2.0, 5.0), 1),
        "subs_gained": random.randint(10, 150)
    }

def update_stats(data, analytics):
    data["stats"]["total_views"] += analytics["views"]
    # Running average of retention
    if data["chart"]["views"]:
        prev_avg = data["stats"]["avg_retention"]
        data["stats"]["avg_retention"] = round((prev_avg + analytics["retention_3s"]) / 2, 1)
    else:
        data["stats"]["avg_retention"] = analytics["retention_3s"]

    # Chart data (last 7 days)
    today = datetime.utcnow().strftime("%a")
    data["chart"]["labels"].append(today)
    data["chart"]["views"].append(analytics["views"])
    if len(data["chart"]["labels"]) > 7:
        data["chart"]["labels"] = data["chart"]["labels"][-7:]
        data["chart"]["views"] = data["chart"]["views"][-7:]

def maybe_create_pr(data):
    # 30% chance to create a PR for optimization
    if random.random() < 0.3 and data["stats"]["pending_prs"] == 0:
        data["stats"]["pending_prs"] = 1
        return True
    return False

def main():
    print("🚀 Starting autonomous pipeline...")

    niche, prompts = load_config()
    data = load_timeline()

    # 1. Generate script
    script = generate_script(prompts)
    data = add_event(data, f"Script generated: {script['hook'][:40]}...")
    print(f"  ✅ Script: {script['hook']}")

    # 2. Generate voice (placeholder)
    data = add_event(data, "Voice generated (ElevenLabs)", details={"cost_usd": 0.003})
    print("  ✅ Voice generated")

    # 3. Fetch stock clips (placeholder)
    data = add_event(data, "Stock clips fetched (8 clips from Pexels)")
    print("  ✅ Stock clips fetched")

    # 4. Assemble video (placeholder)
    data = add_event(data, "Video assembled (FFmpeg, 45s)")
    print("  ✅ Video assembled")

    # 5. Upload to YouTube
    upload_result = simulate_upload()
    data = add_event(data, f"Uploaded to YouTube: {upload_result['video_id']}", details={"url": upload_result["url"]})
    print(f"  ✅ Uploaded: {upload_result['video_id']}")

    # 6. Sync analytics
    analytics = simulate_analytics()
    data = add_event(data, f"Analytics synced: {analytics['views']} views, {analytics['retention_3s']}% @3s", details=analytics)
    update_stats(data, analytics)
    print(f"  ✅ Analytics: {analytics['views']} views, {analytics['retention_3s']}% retention")

    # 7. Analyze & maybe create PR
    if maybe_create_pr(data):
        data = add_event(data, "PR #42 created: Optimize hooks for credit card rewards", status="pr")
        print("  📝 PR created for hook optimization")

    save_timeline(data)
    print("✅ Pipeline complete. Dashboard data updated.")

if __name__ == "__main__":
    main()