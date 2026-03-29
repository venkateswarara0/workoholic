from flask import Blueprint, render_template
from utils.decorators import login_required

apps_bp = Blueprint("apps", __name__, url_prefix="/apps")

@apps_bp.route("/")
@login_required
def apps():
    app_groups = [
        {
            "domain": "Video Editing",
            "goal": "Edit reels, YouTube videos, ads, and client projects.",
            "apps": [
                {"name": "CapCut Web", "url": "https://www.capcut.com", "logo": "https://img.utdstc.com/icon/113/9ab/1139abab25b2298d8eb07e9e260785bcf6e18f190787bf6b71cb30f139ceb0a7:200"},
                {"name": "Canva", "url": "https://www.canva.com", "logo": "https://replacehumans.ai/wp-content/uploads/2025/01/Untitled-design-2025-01-28T101702.381.png"},
                {"name": "YouTube", "url": "https://www.youtube.com", "logo": "https://cdn.simpleicons.org/youtube/FF0000"}
            ]
        },
        {
            "domain": "Graphic Design",
            "goal": "Create social posts, branding visuals, thumbnails, and marketing creatives.",
            "apps": [
                {"name": "Canva", "url": "https://www.canva.com", "logo": "https://replacehumans.ai/wp-content/uploads/2025/01/Untitled-design-2025-01-28T101702.381.png"},
                {"name": "Figma", "url": "https://www.figma.com", "logo": "https://cdn.simpleicons.org/figma/F24E1E"},
                {"name": "Instagram", "url": "https://www.instagram.com", "logo": "https://cdn.simpleicons.org/instagram/E4405F"}
            ]
        },
        {
            "domain": "Web / App Development",
            "goal": "Build websites, apps, UI, and coding projects.",
            "apps": [
                {"name": "GitHub", "url": "https://github.com", "logo": "https://cdn.simpleicons.org/github/000000"},
                {"name": "Replit", "url": "https://replit.com", "logo": "https://cdn.simpleicons.org/replit/F26207"},
                {"name": "ChatGPT", "url": "https://chatgpt.com", "logo": "https://cdn-1.webcatalog.io/catalog/chatgpt/chatgpt-icon-filled-256.png?v=1773016914268"}
            ]
        },
        {
            "domain": "Virtual Assistant / Productivity",
            "goal": "Manage tasks, docs, calendars, notes, and client support efficiently.",
            "apps": [
                {"name": "Notion", "url": "https://www.notion.so", "logo": "https://cdn.simpleicons.org/notion/000000"},
                {"name": "Google Drive", "url": "https://drive.google.com", "logo": "https://cdn.simpleicons.org/googledrive/34A853"},
                {"name": "Google Docs", "url": "https://docs.google.com", "logo": "https://cdn.simpleicons.org/googledocs/4285F4"}
            ]
        },
        {
            "domain": "Social Media Management",
            "goal": "Grow audience, manage posts, and build content systems.",
            "apps": [
                {"name": "Instagram", "url": "https://www.instagram.com", "logo": "https://cdn.simpleicons.org/instagram/E4405F"},
                {"name": "YouTube", "url": "https://www.youtube.com", "logo": "https://cdn.simpleicons.org/youtube/FF0000"},
                {"name": "Canva", "url": "https://www.canva.com", "logo": "https://replacehumans.ai/wp-content/uploads/2025/01/Untitled-design-2025-01-28T101702.381.png"}
            ]
        },
        {
            "domain": "Content Writing / Blogging",
            "goal": "Write blogs, content, copy, and SEO-based articles.",
            "apps": [
                {"name": "ChatGPT", "url": "https://chatgpt.com", "logo": "https://cdn-1.webcatalog.io/catalog/chatgpt/chatgpt-icon-filled-256.png?v=1773016914268"},
                {"name": "Google Docs", "url": "https://docs.google.com", "logo": "https://cdn.simpleicons.org/googledocs/4285F4"},
                {"name": "Medium", "url": "https://medium.com", "logo": "https://cdn.simpleicons.org/medium/000000"}
            ]
        },
        {
            "domain": "Digital Products",
            "goal": "Create and sell templates, ebooks, and digital assets.",
            "apps": [
                {"name": "Canva", "url": "https://www.canva.com", "logo": "https://replacehumans.ai/wp-content/uploads/2025/01/Untitled-design-2025-01-28T101702.381.png"},
                {"name": "Shopify", "url": "https://www.shopify.com", "logo": "https://cdn.simpleicons.org/shopify/7AB55C"},
                {"name": "Notion", "url": "https://www.notion.so", "logo": "https://cdn.simpleicons.org/notion/000000"}
            ]
        },
        {
            "domain": "Dropshipping",
            "goal": "Research products, build store, and run online selling systems.",
            "apps": [
                {"name": "Shopify", "url": "https://www.shopify.com", "logo": "https://cdn.simpleicons.org/shopify/7AB55C"},
                {"name": "Instagram", "url": "https://www.instagram.com", "logo": "https://cdn.simpleicons.org/instagram/E4405F"},
                {"name": "YouTube", "url": "https://www.youtube.com", "logo": "https://cdn.simpleicons.org/youtube/FF0000"}
            ]
        },
        {
            "domain": "Trading",
            "goal": "Learn charts, analysis, and disciplined market tracking.",
            "apps": [
                {"name": "TradingView", "url": "https://www.tradingview.com", "logo": "https://cdn.simpleicons.org/tradingview/131622"},
                {"name": "YouTube", "url": "https://www.youtube.com", "logo": "https://cdn.simpleicons.org/youtube/FF0000"},
                {"name": "ChatGPT", "url": "https://chatgpt.com", "logo": "https://cdn-1.webcatalog.io/catalog/chatgpt/chatgpt-icon-filled-256.png?v=1773016914268"}
            ]
        },
        {
            "domain": "Digital Marketing",
            "goal": "Run content, ads, SEO, funnels, and audience growth.",
            "apps": [
                {"name": "Google Analytics", "url": "https://analytics.google.com", "logo": "https://cdn.simpleicons.org/googleanalytics/E37400"},
                {"name": "Google Ads", "url": "https://ads.google.com", "logo": "https://cdn.simpleicons.org/googleads/4285F4"},
                {"name": "Instagram", "url": "https://www.instagram.com", "logo": "https://cdn.simpleicons.org/instagram/E4405F"}
            ]
        },
        {
            "domain": "Freelancing",
            "goal": "Find clients, get projects, and increase income.",
            "apps": [
                {"name": "Fiverr", "url": "https://www.fiverr.com", "logo": "https://cdn.simpleicons.org/fiverr/1DBF73"},
                {"name": "Upwork", "url": "https://www.upwork.com", "logo": "https://cdn.simpleicons.org/upwork/6FDA44"},
                {"name": "LinkedIn", "url": "https://www.linkedin.com", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0bGEl9v47XieEtHyj0TqTr1tOXJmib-KHtw&s"},
                {"name": "Freelancer", "url": "https://www.freelancer.com", "logo": "https://cdn.simpleicons.org/freelancer/29B2FE"},
                {"name": "PeoplePerHour", "url": "https://www.peopleperhour.com", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSEg_Q6dl5wFVV6iIKBsvKADgVgMLJvIaUs-A&s"},
                {"name": "Contra", "url": "https://contra.com", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAZGF4ATG-OTtaCrADq1n06JtFbhIMvPdz3A&s"},
                {"name": "Guru", "url": "https://www.guru.com", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSIZV77QKmuSIiba3YBK2bVPAdJbuiTyyGe8A&s"}
            ]
        },
        {
            "domain": "DSA",
            "goal": "Practice coding problems daily and improve problem-solving skill.",
            "apps": [
                {"name": "LeetCode", "url": "https://leetcode.com", "logo": "https://cdn.simpleicons.org/leetcode/FFA116"},
                {"name": "GeeksforGeeks", "url": "https://www.geeksforgeeks.org", "logo": "https://cdn.simpleicons.org/geeksforgeeks/2F8D46"},
                {"name": "HackerRank", "url": "https://www.hackerrank.com", "logo": "https://cdn.simpleicons.org/hackerrank/00EA64"}
            ]
        }
    ]

    return render_template("apps.html", app_groups=app_groups)