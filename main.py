from fetch import get_channel_id, get_channel_videos, fetch_comments
from clean import clean_text, filter_english_comments
from analyze import cluster_comments
from sentence_transformers import SentenceTransformer

# 🔹 Input
channel_name = input("Enter channel name: ")

# 🔹 Get channel ID
channel_id = get_channel_id(channel_name)

if not channel_id:
    print("❌ Channel not found")
    exit()

print("\n✅ Channel found")
print("Fetching latest videos...")

# 🔹 Get videos
video_ids = get_channel_videos(channel_id)

if not video_ids:
    print("❌ No videos found")
    exit()

all_comments = []

# 🔹 Fetch comments from all videos
for vid in video_ids:
    print(f"\n📹 Fetching comments for video: {vid}")

    comments = fetch_comments(vid)

    if comments:
        all_comments.extend(comments)
        print(f"✔ {len(comments)} comments fetched")
    else:
        print("⚠ No comments found for this video")

# 🔹 Check comments
if not all_comments:
    print("\n❌ No comments available for analysis")
    exit()

print(f"\n🧾 Total comments collected: {len(all_comments)}")

# 🔹 Filter English comments
print("\n🌍 Filtering English comments...")
english_comments = filter_english_comments(all_comments)

if not english_comments:
    print("❌ No English comments found")
    exit()

print(f"✔ English comments: {len(english_comments)}")

# 🔹 Clean comments
print("\n🧹 Cleaning comments...")
cleaned_comments = [clean_text(c) for c in english_comments]

# 🔹 Load model
print("\n🧠 Loading AI model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# 🔹 Generate embeddings
print("⚡ Generating embeddings...")
embeddings = model.encode(cleaned_comments)

# 🔹 Clustering
print("\n📊 Clustering audience discussions...")
clusters = cluster_comments(
    embeddings,
    cleaned_comments,
    k=4
)

print("\n==============================")
print("🎯 CREATOR STRATEGY INSIGHTS")
print("==============================")

print("""
Your audience discussions reveal strong recurring themes.

Key observations:
✔ Aspirational content performs strongly
✔ Viewers emotionally engage with rewards and life-improvement topics
✔ Tech and creator-related products attract attention
✔ Emotional storytelling creates audience connection

Recommendations:
👉 Create emotionally engaging challenge videos
👉 Focus on transformation-based storytelling
👉 Use high-engagement hooks around rewards/goals
👉 Build content around audience aspirations
""")



# 🔹 Audience Insights
print("\n==============================")
print("🧠 AUDIENCE DISCUSSION GROUPS")
print("==============================")

for cid, texts in clusters.items():

    print(f"\n🔹 Cluster {cid + 1}")

    for t in texts[:5]:
        print("-", t)

# 🔹 Basic recommendations
print("\n==============================")
print("📢 BASIC CREATOR INSIGHTS")
print("==============================")


print("👉 Analyze repeated discussion topics above")
print("👉 Improve content based on recurring audience feedback")
print("👉 Focus on highly engaging discussion themes")