import time


# VIDEO DATABASE
videos = [
    {"title": "Funny Cat Meme", "category": "Meme"},
    {"title": "Gaming Highlights", "category": "Gaming"},
    {"title": "Funny Dog Video", "category": "Meme"},
    {"title": "Basketball Tricks", "category": "Sports"},
    {"title": "Gaming Meme", "category": "Gaming"},
    {"title": "Travel in Japan", "category": "Travel"},
    {"title": "Funny School Meme", "category": "Meme"},
    {"title": "Football Highlights", "category": "Sports"},
    {"title": "Gaming Tutorial", "category": "Gaming"},
    {"title": "Beach Travel Video", "category": "Travel"}
]


# INITIAL RECOMMENDATION SCORES
# Every category starts equally
scores = {
    "Meme": 10,
    "Gaming": 10,
    "Sports": 10,
    "Travel": 10
}



# USER BEHAVIOR HISTORY
history = []


# HELPER FUNCTIONS
def print_border():
    print("=" * 60)


def pause(seconds=1):
    time.sleep(seconds)



# PROCESS USER BEHAVIOR
def process_video(video, watch_percent, liked):
    category = video["category"]

    score_change = 0
    actions = []

    print()
    print_border()
    print("PROCESSING USER BEHAVIOR")
    print_border()

    print(f"Video       : {video['title']}")
    print(f"Category    : {category}")
    print(f"Watch Time  : {watch_percent}%")
    print(f"Liked       : {'Yes' if liked else 'No'}")

    pause(1)


    # RULE 1 - WATCH TIME
    if watch_percent >= 90:
        scores[category] += 3
        score_change += 3

        actions.append("Watched ≥ 90% (+3)")

        print()
        print("✓ RULE 1 TRIGGERED")
        print("  User watched at least 90% of the video.")
        print(f"  {category} score +3")

    elif watch_percent < 15:
        scores[category] -= 2
        score_change -= 2

        actions.append("Watched < 15% (-2)")

        print()
        print("↓ LOW WATCH TIME")
        print("  User watched less than 15% of the video.")
        print(f"  {category} score -2")

    else:
        actions.append("Normal watch time (0)")

        print()
        print("• Normal watch time.")
        print("  No watch-time adjustment.")

    pause(1)

    # RULE 2 - LIKE
    if liked:
        scores[category] += 2
        score_change += 2

        actions.append("Liked (+2)")

        print()
        print("✓ RULE 2 TRIGGERED")
        print("  User liked the video.")
        print(f"  {category} score +2")

    else:
        actions.append("Not liked (0)")

        print()
        print("• User did not like the video.")

    pause(1)


    # SAVE USER BEHAVIOR TO HISTORY
    history.append({
        "video": video["title"],
        "category": category,
        "watch": watch_percent,
        "liked": liked,
        "change": score_change,
        "actions": actions
    })

    print()
    print_border()
    print(f"CURRENT {category.upper()} SCORE: {scores[category]}")
    print_border()

    pause(1)


# SHOW AVAILABLE VIDEOS
def show_videos():
    print()
    print_border()
    print("AVAILABLE VIDEOS")
    print_border()

    for i, video in enumerate(videos, start=1):

        print(
            f"{i:2}. {video['title']:<25} "
            f"[{video['category']}]"
        )

    print()
    print("  0. Finish and generate recommendations")


# SHOW USER BEHAVIOR HISTORY
def show_history():
    print()
    print_border()
    print("USER BEHAVIOR HISTORY")
    print_border()

    if not history:

        print("No interactions recorded.")
        return

    for i, item in enumerate(history, start=1):

        liked_text = "Yes" if item["liked"] else "No"

        print(f"\nInteraction {i}")
        print(f"  Video      : {item['video']}")
        print(f"  Category   : {item['category']}")
        print(f"  Watch Time : {item['watch']}%")
        print(f"  Liked      : {liked_text}")

        print("  Adaptation :")

        for action in item["actions"]:
            print(f"      - {action}")

        if item["change"] > 0:
            print(
                f"  Score Change: +{item['change']}"
            )
        elif item["change"] < 0:
            print(
                f"  Score Change: {item['change']}"
            )
        else:
            print("  Score Change: 0")


# SHOW FINAL RECOMMENDATION SCORES
def show_scores():
    print()
    print_border()
    print("FINAL RECOMMENDATION SCORES")
    print_border()

    ranked_categories = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    for rank, category in enumerate(ranked_categories, start=1):
        print(
            f"{rank}. {category:<10} "
            f"Score: {scores[category]}"
        )


# GENERATE PERSONALIZED MIXED FEED
def generate_feed():

    print()
    print_border()
    print("PERSONALIZED MIXED FEED")
    print_border()

    ranked_categories = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    print(
        "\nThe user's higher-interest categories "
        "receive higher priority."
    )

    print(
        "Other categories are still included "
        "for content variety.\n"
    )

    # --------------------------------------------------------
    # Create category priority list
    # --------------------------------------------------------

    # Higher-scoring categories appear earlier.
    #
    # It will not remove the lower-scoring categories.
    # This keeps the recommendation feed mixed.
    recommendation_order = []

    for category in ranked_categories:

        category_videos = [
            video for video in videos
            if video["category"] == category
        ]

        # Add all videos from this category.
        recommendation_order.extend(category_videos)


    # Display feed
    for i, video in enumerate(
        recommendation_order,
        start=1
    ):

        print(
            f"{i:2}. {video['title']:<25} "
            f"[{video['category']}]"
        )

        pause(0.15)


# INTERACTIVE MODE
def interactive_mode():
    print()
    print_border()
    print("INTERACTIVE MODE")
    print_border()

    print(
        "\nInteract with the videos one at a time."
    )

    print(
        "Your watch time and likes will change "
        "the recommendation scores."
    )

    pause(2)

    while True:
        show_videos()
        print()

        # SELECT VIDEO
        while True:

            try:
                choice = int(
                    input("Choose a video: ")
                )
                if 0 <= choice <= len(videos):
                    break
                print(
                    "Please choose a number from "
                    f"0 to {len(videos)}."
                )

            except ValueError:

                print(
                    "Please enter a valid number."
                )

        if choice == 0:

            print()
            print("Finishing user session...")
            pause(1)

            break

        selected_video = videos[choice - 1]

        print()
        print_border()
        print("VIDEO SELECTED")
        print_border()

        print(
            f"▶ {selected_video['title']}"
        )

        print(
            f"Category: {selected_video['category']}"
        )

        pause(1)

        # WATCH TIME
        while True:
            try:
                watch_percent = float(
                    input(
                        "\nWatch percentage (0-100): "
                    )
                )
                if 0 <= watch_percent <= 100:
                    break

                print(
                    "Please enter a value between "
                    "0 and 100."
                )

            except ValueError:
                print("Please enter a valid number.")

        # LIKE
        while True:

            liked_input = input("Did you like the video? (y/n): ").lower().strip()

            if liked_input in ["y", "n"]:
                break

            print("Please enter 'y' or 'n'.")

        liked = liked_input == "y"

        # PROCESS INTERACTION
        process_video( selected_video, watch_percent, liked)
        print()
        print("Interaction recorded.")
        pause(1)



# DEMO MODE
def demo_mode():

    print()
    print_border()
    print("DEMO MODE")
    print_border()

    print("\nRunning a sample user session...")

    pause(2)

    # Gaming:
    # High watch time + Like
    process_video(
        videos[1],
        watch_percent=95,
        liked=True
    )

    # Meme:
    # High watch time + No Like
    process_video(
        videos[0],
        watch_percent=92,
        liked=False
    )

    # Travel:
    # Very low watch time + No Like
    process_video(
        videos[5],
        watch_percent=8,
        liked=False
    )

    # Sports:
    # Very low watch time + Like
    process_video(
        videos[3],
        watch_percent=10,
        liked=True
    )

    # Gaming:
    # High watch time + No Like
    process_video(
        videos[4],
        watch_percent=97,
        liked=False
    )

    print()
    print("Demo completed.")
    pause(1)


# FINAL RESULT
def show_final_result():

    show_history()

    pause(2)

    show_scores()

    pause(2)

    generate_feed()



def main():
    print()
    print_border()
    print("Adaptive Video Recommendation System")
    print_border()

    print("\nChoose how you want to run the system:")
    print()
    print("1. Interactive Mode")
    print("2. Demo Mode")
    print("3. Exit")

    while True:
        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            interactive_mode()
            show_final_result()
            break

        elif choice == "2":
            demo_mode()
            show_final_result()
            break

        elif choice == "3":
            print("\nExiting program...")
            pause(1)
            break

        else:
            print(
                "Invalid choice. Please enter 1, 2, or 3."
            )

if __name__ == "__main__":
    main()
