import itertools
from datetime import datetime
from typing import Dict, List, Optional

from database import load_data, save_data


def _generate_post_id(posts: List[Dict]) -> str:
    existing = {post["id"] for post in posts}
    for num in itertools.count(1):
        candidate = f"P{num:05d}"
        if candidate not in existing:
            return candidate


def create_post(author: str) -> Optional[Dict]:
    """Prompt user for post details and persist the new post."""
    data = load_data()
    title = input("Post title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return None

    content = input("Post content:\n").strip()
    category = input("Category: ").strip() or "General"
    post = {
        "id": _generate_post_id(data["posts"]),
        "title": title,
        "content": content,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "author": author,
    }
    data["posts"].append(post)
    save_data(data)
    print(f"Post '{title}' created with ID {post['id']}.")
    return post


def list_all_posts() -> List[Dict]:
    data = load_data()
    posts = data["posts"]
    if not posts:
        print("No posts available.")
        return []

    for post in posts:
        _print_post(post)
    return posts


def list_posts_by_date(target_date: str) -> List[Dict]:
    posts = [p for p in load_data()["posts"] if p["date"] == target_date]
    if not posts:
        print("No posts on that date.")
        return []
    for post in posts:
        _print_post(post)
    return posts


def list_posts_by_category(category: str) -> List[Dict]:
    posts = [p for p in load_data()["posts"] if p["category"].lower() == category.lower()]
    if not posts:
        print("No posts in that category.")
        return []
    for post in posts:
        _print_post(post)
    return posts


def search_posts(keyword: str) -> List[Dict]:
    keyword_lower = keyword.lower()
    posts = [
        p
        for p in load_data()["posts"]
        if keyword_lower in p["title"].lower() or keyword_lower in p["content"].lower()
    ]
    if not posts:
        print("No matching posts found.")
        return []
    for post in posts:
        _print_post(post)
    return posts


def get_daily_posts() -> List[Dict]:
    today = datetime.now().strftime("%Y-%m-%d")
    return list_posts_by_date(today)


def get_trending_posts() -> List[Dict]:
    data = load_data()
    comment_counts = {}
    for comment in data["comments"]:
        comment_counts[comment["post_id"]] = comment_counts.get(comment["post_id"], 0) + 1

    posts = sorted(
        data["posts"],
        key=lambda p: comment_counts.get(p["id"], 0),
        reverse=True,
    )
    trend = posts[:5]
    if not trend:
        print("No posts available.")
        return []

    print("Trending posts (most comments first):")
    for post in trend:
        count = comment_counts.get(post["id"], 0)
        print(f"{post['id']} - {post['title']} ({count} comments)")
    return trend


def _print_post(post: Dict) -> None:
    print("-" * 60)
    print(f"ID: {post['id']} | Author: {post['author']} | Date: {post['date']}")
    print(f"Title: {post['title']} ({post['category']})")
    print(post["content"])

