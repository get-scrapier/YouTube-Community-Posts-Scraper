"""YouTube Community Posts Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_youtube_community_posts import YoutubeCommunityPosts

client = YoutubeCommunityPosts()  # reads SCRAPIER_API_KEY

for post in client.iter_community_posts("@MrBeast",
                                        max_items=75):
    if post["attachment_type"] == "poll":
        print(post["text"][:60], post["poll_choices"])
