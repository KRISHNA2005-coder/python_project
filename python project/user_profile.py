from typing import Dict

from database import load_data


def show_user_profile(username: str) -> Dict:
    data = load_data()
    user = next((u for u in data["users"] if u["username"] == username), None)
    if not user:
        print("User not found.")
        return {}

    post_count = sum(1 for post in data["posts"] if post["author"] == username)
    comment_count = sum(1 for comment in data["comments"] if comment["commenter"] == username)

    print("-" * 40)
    print(f"Username: {user['username']}")
    print(f"Joined: {user['join_date']}")
    print(f"Posts created: {post_count}")
    print(f"Comments made: {comment_count}")
    print("-" * 40)
    return {
        "username": user["username"],
        "join_date": user["join_date"],
        "post_count": post_count,
        "comment_count": comment_count,
    }


