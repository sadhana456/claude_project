"""All TechLab site content: contact, feature list and the three courses."""
from urllib.parse import quote

EMAIL = "techlab.classes@gmail.com"


def build_mailto(course: str) -> str:
    """A mailto link asking the price of `course`, with the useful questions pre-filled."""
    subject = f"Price enquiry: {course}"
    body = (
        "Hello TechLab,\n\n"
        f'I would like to know the price for "{course}".\n\n'
        "1-to-1 or Group: \n"
        "Your country / time zone: \n"
        "My coding experience so far: \n\n"
        "Thank you!"
    )
    return f"mailto:{EMAIL}?subject={quote(subject, safe='')}&body={quote(body, safe='')}"


FEATURE_GROUPS = [
    {"name": "Basics", "level": "Course 1", "items": [
        ("Install and first session", "Set up Claude Code on Windows, Mac or Linux and start your first chat in a project."),
        ("Writing good requests", "Ask clearly so Claude understands exactly what you want."),
        ("Reading and editing files", "Let Claude explain code and make safe changes you can review."),
        ("Running commands", "Run programs, install packages and see the results."),
        ("Permissions and safety", "Choose what Claude may do alone and what needs your OK."),
        ("IDE integration", "Use Claude Code inside VS Code or JetBrains."),
    ]},
    {"name": "Real projects", "level": "Course 2", "items": [
        ("CLAUDE.md and memory", "Give Claude lasting notes about your project and your style."),
        ("Planning before building", "Agree a plan first so big jobs go the right way."),
        ("Git and GitHub", "Save versions, open pull requests and share your work."),
        ("Testing and debugging", "Find bugs step by step and prove the fix works."),
        ("Slash commands", "Shortcuts like /init and /review for everyday jobs."),
    ]},
    {"name": "Advanced", "level": "Course 3", "items": [
        ("Hooks", "Run your own checks automatically, for example before every edit."),
        ("Skills", "Teach Claude a repeatable way of working, saved as a file."),
        ("MCP servers", "Connect Claude to tools like GitHub, databases and browsers."),
        ("Subagents", "Split a big job among helper agents that work in parallel."),
        ("Agent SDK", "Build your own AI agent app in Python or JavaScript."),
        ("Scheduled tasks", "Let Claude run jobs on a timetable, like a daily report."),
    ]},
]


def _lesson(title, goal, topics, practice):
    return {"title": title, "goal": goal, "topics": topics, "practice": practice}


COURSES = [
    {
        "n": 1, "slug": "course-basics", "name": "Claude Code Basics",
        "who": "Complete beginners", "length": "6 lessons",
        "learn": ["Installing and starting Claude Code", "Clear requests and reviewing changes",
                  "Commands, files and permissions"],
        "build": "A small Python or JavaScript app, built with Claude",
        "intro": "Your first steps with Claude Code. You will install it, talk to it, and use it to read, "
                 "change and run real code, safely and with full control.",
        "need": "A laptop (Windows, Mac or Linux), internet, and a Claude account. No coding experience needed.",
        "after": "You can start Claude Code in any project, ask for what you want clearly, check every change "
                 "it makes, and build a small working program.",
        "lessons": [
            _lesson("Welcome and setup", "Install Claude Code and run your first session.",
                    ["What Claude Code is", "The terminal in 15 minutes", "Installing and signing in",
                     "Starting claude in a folder"],
                    "Install Claude Code, open a sample project and ask Claude to explain what the project does."),
            _lesson("Talking to Claude", "Write requests that get the result you want the first time.",
                    ["Clear, specific requests", "Pointing at files with @", "Improving a result step by step",
                     "Stopping and starting fresh"],
                    "Ask Claude for a tip calculator in Python, then improve it three times with follow-up requests."),
            _lesson("Reading and editing code", "Let Claude change code while you stay in control.",
                    ["How Claude reads a project", "Reviewing a change before you accept",
                     "Saying no and asking again", "Going back with rewind"],
                    "Ask Claude to add a feature to a small app. Review the change, reject one part, and accept the rest."),
            _lesson("Running commands", "Use Claude to run programs and fix what goes wrong.",
                    ["Running your code", "Installing packages with pip or npm", "Reading error messages",
                     "Asking Claude to fix an error"],
                    "Run a script that has a missing package and a bug. Let Claude install the package and fix the bug."),
            _lesson("Permissions and safety", "Decide what Claude may do alone and what needs your OK.",
                    ["Permission prompts", "Plan mode and accept-edits mode", "Allow and deny rules",
                     "Keeping passwords and keys private"],
                    "Set rules so Claude can run tests freely but must ask before deleting any file."),
            _lesson("Your editor and a mini project",
                    "Use Claude Code in VS Code and build a complete small program.",
                    ["VS Code and JetBrains extensions", "Seeing changes side by side", "Putting it all together"],
                    "Build a to-do list program in Python or JavaScript from an empty folder."),
        ],
        "final": {"title": "To-do list app",
                  "desc": "A working command-line app you build with Claude from scratch.",
                  "items": ["Add, list and complete tasks", "Tasks saved to a file",
                            "You can explain every part of the code"]},
    },
    {
        "n": 2, "slug": "course-projects", "name": "Building Real Projects",
        "who": "Some coding experience", "length": "8 lessons", "featured": True,
        "learn": ["Planning and CLAUDE.md", "Git, GitHub and pull requests", "Testing and debugging"],
        "build": "Your own portfolio website, published online",
        "intro": "Work the way professional developers do: plan first, save every version with Git, test your "
                 "code, and fix bugs step by step. You finish with a real website online.",
        "need": "Course 1, or basic Python or JavaScript and Claude Code already installed. A free GitHub account.",
        "after": "You can plan and build a full project with Claude, keep it in GitHub, prove it works with "
                 "tests, and publish it for others to see.",
        "lessons": [
            _lesson("Project memory with CLAUDE.md",
                    "Teach Claude about your project once, so it remembers every time.",
                    ["Creating CLAUDE.md with /init", "Project rules and style", "Personal and project memory",
                     "Keeping it short and useful"],
                    "Write a CLAUDE.md for your portfolio project with its goals, tools and rules."),
            _lesson("Plan before you build", "Agree a plan with Claude before it writes any code.",
                    ["Plan mode", "Breaking big jobs into steps", "Changing the plan", "Approving and building"],
                    "Plan your portfolio website with Claude: pages, sections and files, before any code is written."),
            _lesson("Git basics with Claude", "Save every version of your work and go back when needed.",
                    ["What Git is and why", "Commits with good messages", "Branches for new features",
                     "Undoing a mistake"],
                    "Turn your project into a Git repo and make five clear commits as you build."),
            _lesson("GitHub and pull requests", "Share your code and review changes like a team.",
                    ["Pushing to GitHub", "Opening a pull request", "Reading a code review",
                     "The gh command-line tool"],
                    "Push your project to GitHub and open a pull request for a new section of your site."),
            _lesson("Testing your code", "Prove your code works, and keeps working.",
                    ["Why tests matter", "pytest for Python, Jest for JavaScript", "Writing the test first",
                     "Running tests after every change"],
                    "Ask Claude to write tests for your contact form, watch one fail, then make it pass."),
            _lesson("Debugging step by step", "Find the real cause of a bug instead of guessing.",
                    ["Reading stack traces", "Reproducing the bug", "Finding the cause with Claude",
                     "Checking the fix"],
                    "Fix three planted bugs in a sample project, explaining the cause of each."),
            _lesson("Slash commands and shortcuts", "Save time with built-in and your own commands.",
                    ["Useful built-in commands", "Writing your own command", "Sharing commands with a team",
                     "Keyboard shortcuts"],
                    "Create a /check command that runs your tests and reviews your latest changes."),
            _lesson("Publish your project", "Put your website online for anyone to visit.",
                    ["GitHub Pages", "Final checks on phone and laptop", "A good README", "Showing it on your CV"],
                    "Publish your portfolio website and share the link."),
        ],
        "final": {"title": "Your portfolio website",
                  "desc": "A personal website, planned, tested and published on GitHub Pages.",
                  "items": ["Your projects and skills", "Works on phone and laptop",
                            "Code on GitHub with clear history", "Live link for your CV or applications"]},
    },
    {
        "n": 3, "slug": "course-advanced", "name": "Advanced & Automation",
        "who": "Developers", "length": "8 lessons",
        "learn": ["Hooks, skills and slash commands", "MCP servers and subagents",
                  "The Agent SDK and scheduled tasks"],
        "build": "A custom AI agent that automates a real task",
        "intro": "Make Claude Code work for you automatically. Connect it to other tools, teach it your "
                 "workflows, run it on a schedule, and build your own AI agent.",
        "need": "Course 2, or good Python or JavaScript, Git and GitHub. Comfortable with the terminal.",
        "after": "You can customise and automate Claude Code, connect it to outside tools, and build and run "
                 "your own AI agents.",
        "lessons": [
            _lesson("Settings and configuration", "Set up Claude Code exactly the way you work.",
                    ["User, project and local settings", "settings.json", "Choosing models",
                     "Environment variables"],
                    "Create shared project settings and private personal settings for the same project."),
            _lesson("Hooks", "Run your own checks automatically while Claude works.",
                    ["Hook events", "Formatting code after every edit", "Blocking risky commands",
                     "Notifications when work is done"],
                    "Add a hook that formats code after each edit and one that blocks deleting important folders."),
            _lesson("Skills", "Teach Claude a repeatable way of working.",
                    ["What a skill is", "Writing a SKILL.md", "Scripts and files in a skill",
                     "When Claude uses a skill"],
                    "Write a skill that turns your notes into a weekly study report in the same format every time."),
            _lesson("MCP servers", "Connect Claude to other tools and data.",
                    ["What MCP is", "Adding a server", "GitHub, browser and database servers", "Using MCP safely"],
                    "Connect a browser server and let Claude test your website by clicking through it."),
            _lesson("Subagents", "Split a big job among helper agents.",
                    ["What subagents are", "Creating your own subagent", "Working in parallel",
                     "When not to use them"],
                    "Create a reviewer subagent that checks every change for bugs before you commit."),
            _lesson("Running Claude without a chat", "Use Claude Code in scripts, CI and on a timetable.",
                    ["Headless mode with claude -p", "GitHub Actions", "Scheduled tasks",
                     "Reading results in your own code"],
                    "Set up a GitHub Action where Claude reviews every new pull request."),
            _lesson("The Claude Agent SDK", "Build your own AI agent app in Python or TypeScript.",
                    ["Agent SDK basics", "Giving an agent tools", "Controlling permissions",
                     "Handling results and errors"],
                    "Build a small agent that reads a folder of files and writes a summary report."),
            _lesson("Final project", "Design, build and run your own automation agent.",
                    ["Choosing a real problem", "Planning the agent", "Testing it", "Showing your work"],
                    "Build your final project and present it in class."),
        ],
        "final": {"title": "Your own AI agent",
                  "desc": "An agent that automates a real task from your study, work or life.",
                  "items": ["Built with the Agent SDK or headless Claude Code",
                            "Uses at least one tool or MCP server", "Tested and documented on GitHub",
                            "Presented live in class"]},
    },
]

COURSES_BY_SLUG = {c["slug"]: c for c in COURSES}
