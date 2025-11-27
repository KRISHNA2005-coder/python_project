from collections import defaultdict
from typing import Dict, List

import matplotlib.pyplot as plt
import pandas as pd

from database import load_data


def _build_post_dataframe(posts: List[Dict]) -> pd.DataFrame:
    if not posts:
        return pd.DataFrame(columns=["id", "author", "category", "date", "content"])
    return pd.DataFrame(posts)


def _build_comment_counts(comments: List[Dict]) -> Dict[str, int]:
    counts: Dict[str, int] = defaultdict(int)
    for comment in comments:
        counts[comment["post_id"]] += 1
    return counts


def show_statistics() -> None:
    data = load_data()
    posts = data["posts"]
    comments = data["comments"]
    if not posts:
        print("No posts available for statistics.")
        return

    post_df = _build_post_dataframe(posts)
    comment_counts = _build_comment_counts(comments)
    post_df["comment_count"] = post_df["id"].map(comment_counts).fillna(0).astype(int)
    post_df["word_count"] = post_df["content"].apply(lambda c: len(c.split()))

    most_active_user = post_df["author"].mode().iat[0]
    avg_post_length = post_df["word_count"].mean()
    most_commented_post = post_df.sort_values("comment_count", ascending=False).iloc[0]

    print("=== Statistics ===")
    print(f"Total posts: {len(posts)}")
    print(f"Total comments: {len(comments)}")
    print(f"Most active user: {most_active_user}")
    print(f"Average post length (words): {avg_post_length:.2f}")
    print(f"Most commented post: {most_commented_post['title']} ({most_commented_post['comment_count']} comments)")


def show_graphs() -> None:
    data = load_data()
    posts = data["posts"]
    comments = data["comments"]
    if not posts:
        print("No posts available for analytics.")
        return

    post_df = _build_post_dataframe(posts)
    post_df["date"] = pd.to_datetime(post_df["date"])
    post_df["word_count"] = post_df["content"].apply(lambda c: len(c.split()))
    comment_counts = _build_comment_counts(comments)
    post_df["comment_count"] = post_df["id"].map(comment_counts).fillna(0)

    # Bar graph: number of posts per user
    posts_per_user = post_df["author"].value_counts()
    plt.figure()
    posts_per_user.plot(kind="bar", color="skyblue")
    plt.title("Posts per User")
    plt.xlabel("User")
    plt.ylabel("Number of Posts")

    # Line graph: posts per day
    posts_per_day = post_df.groupby(post_df["date"].dt.date)["id"].count()
    plt.figure()
    posts_per_day.index = pd.to_datetime(posts_per_day.index)
    posts_per_day.sort_index().plot(kind="line", marker="o")
    plt.title("Posts per Day")
    plt.xlabel("Date")
    plt.ylabel("Number of Posts")

    # Pie chart: posts per category
    posts_per_category = post_df["category"].value_counts()
    plt.figure()
    posts_per_category.plot(kind="pie", autopct="%1.1f%%")
    plt.ylabel("")
    plt.title("Posts per Category")

    plt.show()


