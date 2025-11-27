from datetime import datetime
from typing import Dict, List, Optional

from database import load_data, save_data


def add_comment(post_id: str, commenter: str) -> Optional[Dict]:
    data = load_data()
    if not any(p["id"] == post_id for p in data["posts"]):
        print("Post not found.")
        return None

    content = input("Enter comment: ").strip()
    if not content:
        print("Comment cannot be empty.")
        return None

    comment = {
        "post_id": post_id,
        "commenter": commenter,
        "content": content,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    data["comments"].append(comment)
    save_data(data)
    print("Comment added.")
    return comment


def get_comments_for_post(post_id: str) -> List[Dict]:
    comments = [c for c in load_data()["comments"] if c["post_id"] == post_id]
    if not comments:
        print("No comments for this post.")
        return []
    for comment in comments:
        print(f"[{comment['timestamp']}] {comment['commenter']}: {comment['content']}")
    return comments


