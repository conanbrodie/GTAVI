"""
GTA VI Short-Form Content Studio — Analytics Dashboard
Aggregates performance data across YouTube Shorts, TikTok, Instagram Reels, and Facebook Reels.

Setup:
1. pip install gspread pandas google-auth matplotlib
2. Set up Google Cloud credentials and share a Google Sheet with the service account
3. Configure the SHEET_ID below

Usage:
    python analytics_dashboard.py --week 2026-07-04
"""

import argparse
import json
from datetime import datetime, timedelta
from collections import defaultdict

# Mock data structure for demonstration — replace with actual API calls
SAMPLE_DATA = {
    "shorts": [
        {
            "id": "short_001",
            "title": "I Found a Red Dead Redemption 2 Easter Egg in GTA 6 Trailer 2",
            "date": "2026-07-04",
            "platforms": {
                "youtube_shorts": {"views": 15420, "avg_duration_pct": 58, "likes": 890, "comments": 234, "shares": 45, "subs_gained": 67},
                "tiktok": {"views": 28300, "avg_duration_pct": 52, "likes": 1420, "comments": 389, "shares": 112, "followers_gained": 89},
                "instagram_reels": {"views": 12100, "avg_duration_pct": 45, "likes": 756, "comments": 145, "shares": 34, "followers_gained": 52},
                "facebook_reels": {"views": 8400, "avg_duration_pct": 41, "likes": 423, "comments": 89, "shares": 67, "followers_gained": 31}
            },
            "hook_type": "hidden_detail",
            "thumbnail_type": "split_screen",
            "tier": "T1"
        }
    ]
}


def calculate_kpis(shorts_data):
    """Calculate aggregated KPIs across all Shorts."""
    total_views = 0
    total_likes = 0
    total_comments = 0
    total_shares = 0
    total_followers = 0
    retention_rates = []
    
    platform_breakdown = defaultdict(lambda: {"views": 0, "likes": 0, "comments": 0, "shares": 0})
    
    for short in shorts_data:
        for platform, metrics in short["platforms"].items():
            total_views += metrics["views"]
            total_likes += metrics["likes"]
            total_comments += metrics["comments"]
            total_shares += metrics["shares"]
            total_followers += metrics.get("followers_gained", metrics.get("subs_gained", 0))
            retention_rates.append(metrics["avg_duration_pct"])
            
            platform_breakdown[platform]["views"] += metrics["views"]
            platform_breakdown[platform]["likes"] += metrics["likes"]
            platform_breakdown[platform]["comments"] += metrics["comments"]
            platform_breakdown[platform]["shares"] += metrics["shares"]
    
    avg_retention = sum(retention_rates) / len(retention_rates) if retention_rates else 0
    
    # Engagement rates
    like_rate = (total_likes / total_views * 100) if total_views else 0
    comment_rate = (total_comments / total_views * 100) if total_views else 0
    share_rate = (total_shares / total_views * 100) if total_views else 0
    
    return {
        "total_views": total_views,
        "total_likes": total_likes,
        "total_comments": total_comments,
        "total_shares": total_shares,
        "total_followers_gained": total_followers,
        "avg_retention_pct": round(avg_retention, 1),
        "like_rate_pct": round(like_rate, 2),
        "comment_rate_pct": round(comment_rate, 2),
        "share_rate_pct": round(share_rate, 2),
        "platform_breakdown": dict(platform_breakdown)
    }


def identify_best_performers(shorts_data):
    """Identify top and bottom performers by key metrics."""
    if not shorts_data:
        return {}
    
    # Best by views
    best_views = max(shorts_data, key=lambda x: sum(p["views"] for p in x["platforms"].values()))
    
    # Best by retention
    best_retention = max(shorts_data, key=lambda x: sum(p["avg_duration_pct"] for p in x["platforms"].values()) / len(x["platforms"]))
    
    # Best by engagement rate
    def engagement_rate(short):
        total_views = sum(p["views"] for p in short["platforms"].values())
        total_eng = sum(p["likes"] + p["comments"] + p["shares"] for p in short["platforms"].values())
        return total_eng / total_views if total_views else 0
    
    best_engagement = max(shorts_data, key=engagement_rate)
    
    return {
        "best_views": {"title": best_views["title"], "hook_type": best_views["hook_type"], "thumbnail_type": best_views["thumbnail_type"]},
        "best_retention": {"title": best_retention["title"], "hook_type": best_retention["hook_type"], "thumbnail_type": best_retention["thumbnail_type"]},
        "best_engagement": {"title": best_engagement["title"], "hook_type": best_engagement["hook_type"], "thumbnail_type": best_engagement["thumbnail_type"]}
    }


def generate_weekly_report(week_date, shorts_data):
    """Generate a formatted weekly performance report."""
    kpis = calculate_kpis(shorts_data)
    performers = identify_best_performers(shorts_data)
    
    report = f"""
╔══════════════════════════════════════════════════════════════════╗
║  GTA VI CONTENT STUDIO — WEEKLY ANALYTICS REPORT                ║
║  Week Ending: {week_date}                                      ║
╚══════════════════════════════════════════════════════════════════╝

📊 OVERALL KPIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Total Views:          {kpis["total_views"]:,}
  Total Likes:          {kpis["total_likes"]:,}
  Total Comments:       {kpis["total_comments"]:,}
  Total Shares:         {kpis["total_shares"]:,}
  New Followers/Subs:   {kpis["total_followers_gained"]:,}
  
  Avg Retention Rate:   {kpis["avg_retention_pct"]}%
  Like Rate:            {kpis["like_rate_pct"]}%
  Comment Rate:         {kpis["comment_rate_pct"]}%
  Share Rate:           {kpis["share_rate_pct"]}%

📈 PLATFORM BREAKDOWN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    for platform, metrics in kpis["platform_breakdown"].items():
        report += f"  {platform.replace('_', ' ').title():20s} | Views: {metrics['views']:>8,} | Likes: {metrics['likes']:>6,} | Comments: {metrics['comments']:>5,}\n"
    
    report += f"""
🏆 TOP PERFORMERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Best Views:      "{performers.get('best_views', {}).get('title', 'N/A')}"
  Best Retention:  "{performers.get('best_retention', {}).get('title', 'N/A')}"
  Best Engagement: "{performers.get('best_engagement', {}).get('title', 'N/A')}"

🧠 PATTERN INSIGHTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Best Hook Type:    {performers.get('best_views', {}).get('hook_type', 'N/A')}
  Best Thumbnail:    {performers.get('best_views', {}).get('thumbnail_type', 'N/A')}
  
  Recommendation for next week:
  → Double down on {performers.get('best_views', {}).get('hook_type', 'N/A').replace('_', ' ')} hooks
  → Test {performers.get('best_retention', {}).get('thumbnail_type', 'N/A').replace('_', ' ')} thumbnails more frequently

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    return report


def main():
    parser = argparse.ArgumentParser(description="GTA VI Content Studio Analytics Dashboard")
    parser.add_argument("--week", type=str, help="Week ending date (YYYY-MM-DD)", default=datetime.now().strftime("%Y-%m-%d"))
    parser.add_argument("--data", type=str, help="Path to JSON data file", default=None)
    args = parser.parse_args()
    
    if args.data and os.path.exists(args.data):
        with open(args.data, "r") as f:
            data = json.load(f)
        shorts = data.get("shorts", [])
    else:
        shorts = SAMPLE_DATA["shorts"]
        print("⚠️  Using sample data. Replace with actual platform API data.\n")
    
    report = generate_weekly_report(args.week, shorts)
    print(report)
    
    # Save to file
    output_path = f"weekly_report_{args.week}.txt"
    with open(output_path, "w") as f:
        f.write(report)
    print(f"📄 Report saved to: {output_path}")


if __name__ == "__main__":
    main()
