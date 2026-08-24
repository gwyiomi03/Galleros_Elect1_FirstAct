# Student's Information
**Name:** Gwynett D. Galleros  
**Section:** CS4D  
**Date:** August 24, 2026  

# Project Overview
This project is a simple adaptive recommendation system inspired by short-form video platforms such as TikTok.

The system observes how a user interacts with videos and adjusts the recommendation score of each content category. The goal is to provide a personalized but varied feed

# How to Run the Code
1. Download the `main.py` file.
2. Run the program
3. Choose a mode
   - Interactive Mode
   - Demo Mode
   - Exit
### Interactive Mode
In Interactive Mode, the user can select videos and provide their behavior. The system updates the recommendation score based on the user's behavior. Choose `0` when finished to display the user's behavior history, final recommendation scores, and personalized feed.
### Demo Mode
Demo Mode automatically runs a sample set of user interactions.

# Two Adaptive Rules
### Rule 1 — Watch Time
```
If a user watches a video for at least 90% of its duration
→ Then increase the recommendation score of that video's category by 3.

Watch time is implicit data because the system infers the user's interest from their viewing behavior.

If the user watches less than 15%, the category score is decreased by 2, indicating possible low interest.
Watching between 15% and 89% does not change the score.
```
### Rule 2 — Like
```
If a user likes a video
→ Then increase the recommendation score of that video's category by 2.

A like is explicit data because the user directly indicates that they are interested in the content.
```

# Personalization Explanation
The system combines watch time and likes to determine which content categories the user may prefer. Categories with higher scores receive higher priority in the recommendation feed. 

The system does not show only the user's preferred content. Other categories are still included so the feed remains varied and allows the user to discover new content.

**In short: more content related to the user's interests, but not only their interests.** 
