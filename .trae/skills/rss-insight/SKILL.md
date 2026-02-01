---
name: "rss-insight"
description: "Fetches RSS feeds, checks for updates, and generates an AI-curated highlight digest. Invoke when user provides an RSS URL or asks to check feed updates."
---

# RSS Insight Skill

This skill allows you to fetch, parse, and analyze RSS feeds to provide the user with the latest updates and intelligent highlights.

## Capabilities
- **Fetch**: Retrieve RSS/Atom feed content from a provided URL.
- **Parse**: Extract articles, titles, summaries, and publication dates.
- **Curate**: Select the most interesting or important stories ("Highlights").
- **Summarize**: Provide concise takeaways for the user.

## Workflow

When this skill is triggered, follow these steps:

1.  **Extract URL**: Identify the RSS feed URL provided by the user. If missing, ask the user for it.
2.  **Fetch & Parse Data**:
    *   Execute the Python script located in this skill's directory: `fetch_rss.py`.
    *   Command: `python3 .trae/skills/rss-insight/fetch_rss.py "<RSS_URL>"`
    *   The script uses standard libraries to fetch and parse the feed, returning a JSON object with the feed title and items.
3.  **Analyze Content**:
    *   Identify the most recent items (e.g., last 24-48 hours or top 5 latest).
    *   **Adaptive Analysis Framework (CRITICAL)**:
        *   First, classify the content type of the item. Then, use the corresponding analysis structure:
        
        *   **Type A: Product / Tool** (e.g., New App, SaaS, Hardware)
            *   **Core Value**: What does it do?
            *   **Pain Point**: What specific user problem is it solving?
            *   **Product Logic**: How does the solution work? (User flow, mechanism)
            *   **Creativity**: What is the "Aha!" moment or unique differentiator?

        *   **Type B: Technology / Science** (e.g., Research, Tutorials, Deep Tech)
            *   **Core Concept**: What is the technical subject?
            *   **Technical Breakthrough**: What is new, faster, cheaper, or better?
            *   **Impact**: How does this change the industry or user experience?

        *   **Type C: Opinion / Narrative / Business** (e.g., Industry Analysis, Essays, Stories)
            *   **Core Argument**: What is the main thesis or viewpoint?
            *   **Narrative Logic**: How does the author prove their point? (Data, history, personal experience)
            *   **Key Takeaway**: What is the actionable insight for the reader?

    *   **Selection Logic**: Pick 1-3 items that appear most significant, unique, or interesting as "Highlights".

4.  **Generate Report**:
    *   **Title**: The name of the Feed.
    *   **✨ Highlights**: For each selected item, provide the analysis based on its type (Type A, B, or C). **Do NOT label it "Type A"**, just use the bolded headers defined above.
    *   **🆕 Latest Updates**: A list of other recent items (Title + Link + Date).
    *   **Verdict**: A summary of the *trends* seen in the products (e.g., "Strong shift towards AI-based developer productivity tools today").

5.  **Save Prompt**:
    *   After generating the output, **ALWAYS** ask the user: "Would you like to save this report to a file?"
    *   Propose a filename in the format: `YYYY-MM-DD-{FeedName}-Insight.md` (e.g., `2024-03-21-Decohack-Insight.md`).
    *   If the user agrees, use the `Write` tool to save it to the current directory.

## Example Output Format

```markdown
# 📰 Feed Name: TechCrunch

## ✨ Highlights
**1. [Big AI Breakthrough](http://...)**
> *Why it matters:* This changes how we approach...
> *Summary:* The article discusses...

## 🆕 Latest Updates
- [New Gadget Released](http://...) - *2 hours ago*
- [Startup Funding News](http://...) - *5 hours ago*
```

## Tips
- If the feed fails to fetch, report the error clearly.
- If the feed is valid but has no recent items, inform the user.
