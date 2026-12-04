# TechLab — Portfolio Site & Claude Code Course (Design)

## Intent
A public profile site for **TechLab**, a teacher with ~10 years' experience who teaches
**Claude Code** (with Python and JavaScript) to **international students**. The site's
job is to earn a stranger's trust and get them to email to ask about a course and its price.
Alongside it, a full end-to-end course curriculum lives as a **Claude Doc** in the user's account.

## Goals
- Students immediately understand what TechLab teaches and who it's for.
- A clear list of every Claude Code feature covered across the courses.
- Three live courses, each with an "Ask for price" action.
- One contact method: **techlab.classes@gmail.com**.
- Simple, clear English (readers are often non-native speakers); mobile-friendly.

## Non-goals
- No payments, booking calendar, login, or published prices.
- No mobile number, no personal name or photo.
- No backend / database / CMS.

## Anti-goals (failure even if it "works")
- Looks generic or untrustworthy — students won't email.
- Jargon-heavy copy a beginner can't follow.
- Any wording that implies affiliation with or endorsement by Anthropic.

## Approaches considered
1. **Plain HTML/CSS (+ tiny JS) on GitHub Pages** — free, own URL, fully owned, and itself a
   teaching example of "built and deployed with Claude Code". **Chosen** (Claude's call; user
   focused on outcomes).
2. Claude artifact page — fastest, but claude.ai link looks less professional; harder to use a custom domain.
3. Next.js/Astro — unnecessary setup for a five-section site.

## Site structure (single page, `index.html`)
1. **Hero** — "TechLab: Learn Claude Code with live classes" · subline for international
   students · button "Ask about courses" (mailto).
2. **What you'll learn** — grid of Claude Code features covered (install & first session,
   prompting, reading/editing files, running commands, permissions, CLAUDE.md & memory,
   planning, git/GitHub, testing & debugging, slash commands, hooks, skills, MCP servers,
   subagents, Agent SDK, scheduled tasks, IDE integration).
3. **Courses** — three cards, each "Live · 1-to-1 or Group", level, what you build, and
   "Ask for price" (mailto with subject = course name, body asks preferred format):
   - Claude Code Basics (beginners)
   - Building Real Projects (some coding)
   - Advanced & Automation (developers)
4. **Why learn with TechLab** — ~10 years teaching, Python & JavaScript, live only,
   1-to-1 or group, beginner-friendly English, online for any country.
5. **Contact** — techlab.classes@gmail.com, short "what to include in your email" hint.

## Course Doc (Claude Doc in user's account)
"TechLab — Claude Code: End-to-End Course": overview, the three courses as modules, each
with lessons (goal, topics, hands-on exercise), plus a final capstone project.

## Files
`C:\claude_project\index.html`, `styles.css`, `script.js` (mailto helpers, mobile nav).

## Left to the builder
Visual style (clean, modern, high contrast), exact copy, icons (inline SVG, no external
dependencies), lesson-level detail of the course doc. GitHub Pages deployment happens
after the site is approved, with the user's go-ahead.
