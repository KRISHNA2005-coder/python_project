from datetime import datetime

from analytics import show_graphs, show_statistics
from auth import login_user, register_user
from comments import add_comment, get_comments_for_post
from posts import (
    create_post,
    get_daily_posts,
    get_trending_posts,
    list_all_posts,
    list_posts_by_category,
    list_posts_by_date,
    search_posts,
)
from user_profile import show_user_profile


def main():
    print("=== Terminal Blogging Platform ===")
    current_user = None #check no. of login

    while True:#infinite loopuntil user choose exit 
        if not current_user:
            print("\n1. Register")
            print("2. Login")
            print("0. Exit")
            choice = input("Select an option: ").strip()
            if choice == "1":
                current_user = register_user()
            elif choice == "2":
                current_user = login_user()
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        else:
            if not _user_menu(current_user["username"]):
                current_user = None


def _user_menu(username: str) -> bool:
    print(f"\nLogged in as {username} | {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("1. Create post")
    print("2. List all posts")
    print("3. List posts by date")
    print("4. List posts by category")
    print("5. Search posts")
    print("6. Today's posts")
    print("7. Trending posts")
    print("8. Add comment to post")
    print("9. View post comments")
    print("10. View my profile")
    print("11. Show analytics statistics")
    print("12. Show analytics graphs")
    print("13. Logout")
    print("0. Exit")
    choice = input("Select an option: ").strip()

    if choice == "1":
        create_post(username)
    elif choice == "2":
        list_all_posts()
    elif choice == "3":
        date_str = input("Enter date (YYYY-MM-DD): ").strip()
        list_posts_by_date(date_str)
    elif choice == "4":
        category = input("Enter category: ").strip()
        list_posts_by_category(category)
    elif choice == "5":
        keyword = input("Enter keyword: ").strip()
        search_posts(keyword)
    elif choice == "6":
        get_daily_posts()
    elif choice == "7":
        get_trending_posts()
    elif choice == "8":
        post_id = input("Post ID: ").strip()
        add_comment(post_id, username)
    elif choice == "9":
        post_id = input("Post ID: ").strip()
        get_comments_for_post(post_id)
    elif choice == "10":
        show_user_profile(username)
    elif choice == "11":
        show_statistics()
    elif choice == "12":
        show_graphs()
    elif choice == "13":
        print("Logged out.")
        return False
    elif choice == "0":
        print("Goodbye!")
        exit()
    else:
        print("Invalid option.")
    return True


if __name__ == "__main__":
    main()


