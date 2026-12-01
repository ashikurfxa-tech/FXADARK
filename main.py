#!/usr/bin/env python3
# ================================================================
#   ███████╗██╗  ██╗ █████╗       ██████╗  █████╗ ██████╗ ██╗  ██╗
#   ██╔════╝╚██╗██╔╝██╔══██╗      ██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
#   █████╗   ╚███╔╝ ███████║█████╗██║  ██║███████║██████╔╝█████╔╝
#   ██╔══╝   ██╔██╗ ██╔══██║╚════╝██║  ██║██╔══██║██╔══██╗██╔═██╗
#   ██║     ██╔╝ ██╗██║  ██║      ██████╔╝██║  ██║██║  ██║██║  ██╗
#   ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
#
#   Project  : FXA-DARK
#   Version  : 1.0
#   Developer: ASHIKUR FXA
#   Platform : Android Termux
#   GitHub   : github.com/ashikurfxa-tech/FXA-DARK
#   Purpose  : Educational Only
# ================================================================

import os
import sys
import time
import json
import datetime
import requests
from colorama import init, Fore, Style

init(autoreset=True)

# ─── COLORS ─────────────────────────────────────────────────────
R  = Fore.RED
G  = Fore.GREEN
C  = Fore.CYAN
Y  = Fore.YELLOW
W  = Fore.WHITE
M  = Fore.MAGENTA
B  = Fore.BLUE
DG = Fore.LIGHTGREEN_EX
RS = Style.RESET_ALL
BD = Style.BRIGHT

# ─── HISTORY FILE ───────────────────────────────────────────────
HISTORY_FILE  = "fxa_history.json"
SETTINGS_FILE = "fxa_settings.json"

# ─── DEFAULT SETTINGS ───────────────────────────────────────────
DEFAULT_SETTINGS = {
    "language":   "English",
    "theme":      "Dark",
    "developer":  "ASHIKUR FXA",
    "version":    "1.0",
    "auto_save":  True,
}

# ================================================================
# UTILITY FUNCTIONS
# ================================================================

def clear():
    os.system("clear")

def slow_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)
    return DEFAULT_SETTINGS.copy()

def save_settings(settings):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f, indent=2)

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(action, detail=""):
    history = load_history()
    history.append({
        "action":    action,
        "detail":    detail,
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    # keep last 100 entries
    history = history[-100:]
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def pause():
    input(f"\n  {Y}[ Press Enter to return to menu ]{RS}")

def divider():
    print(f"  {M}{'═' * 50}{RS}")

def section(title):
    print(f"\n  {M}╔{'═' * 48}╗{RS}")
    print(f"  {M}║{RS}  {C}{BD}{title:<46}{RS}  {M}║{RS}")
    print(f"  {M}╚{'═' * 48}╝{RS}\n")

def result_line(label, value, color=W):
    print(f"  {G}[+]{RS}  {C}{label:<26}{RS}: {color}{BD}{value}{RS}")

def warn(msg):  print(f"  {Y}[!]{RS} {msg}")
def good(msg):  print(f"  {G}[✓]{RS} {msg}")
def bad(msg):   print(f"  {R}[✗]{RS} {msg}")
def info(msg):  print(f"  {C}[*]{RS} {msg}")

# ================================================================
# BANNER
# ================================================================

def print_banner():
    clear()
    banner = f"""
{M}{BD}
  ███████╗██╗  ██╗ █████╗       ██████╗  █████╗ ██████╗ ██╗  ██╗
  ██╔════╝╚██╗██╔╝██╔══██╗      ██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
  █████╗   ╚███╔╝ ███████║█████╗██║  ██║███████║██████╔╝█████╔╝
  ██╔══╝   ██╔██╗ ██╔══██║╚════╝██║  ██║██╔══██║██╔══██╗██╔═██╗
  ██║     ██╔╝ ██╗██║  ██║      ██████╔╝██║  ██║██║  ██║██║  ██╗
  ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
{RS}
  {C}{'━' * 60}{RS}
  {Y}{BD}  Developer: ASHIKUR FXA  |  Version: 1.0  |  Platform: Termux{RS}
  {C}{'━' * 60}{RS}"""
    print(banner)

# ================================================================
# MAIN MENU
# ================================================================

def print_menu():
    menu = f"""
  {M}╔{'═' * 50}╗{RS}
  {M}║{RS}{W}{BD}{'FXA-DARK':^52}{RS}{M}║{RS}
  {M}╠{'═' * 50}╣{RS}
  {M}║{RS}                                                    {M}║{RS}
  {M}║{RS}  {G}[01]{RS} {C}Profile     {RS}  {G}[02]{RS} {C}Security   {RS}  {G}[03]{RS} {C}Recovery{RS}  {M}║{RS}
  {M}║{RS}  {G}[04]{RS} {C}Report      {RS}  {G}[05]{RS} {C}Link       {RS}  {G}[06]{RS} {C}Public  {RS}  {M}║{RS}
  {M}║{RS}  {G}[07]{RS} {C}Login       {RS}  {G}[08]{RS} {C}History    {RS}  {G}[09]{RS} {C}Settings{RS}  {M}║{RS}
  {M}║{RS}  {G}[10]{RS} {C}About       {RS}                                    {M}║{RS}
  {M}║{RS}                                                    {M}║{RS}
  {M}║{RS}  {R}[00]{RS} {R}Exit{RS}                                        {M}║{RS}
  {M}║{RS}                                                    {M}║{RS}
  {M}╠{'═' * 50}╣{RS}
  {M}║{RS}  {Y}➤  Select Option :{RS}                                  {M}║{RS}
  {M}╚{'═' * 50}╝{RS}"""
    print(menu)

# ================================================================
# MODULE 01 — PROFILE CHECKER
# ================================================================

def profile_checker():
    print_banner()
    section("01 — PROFILE CHECKER")
    info("Public Facebook Profile Link Verification")
    divider()

    username = input(f"\n  {G}[FXA]{RS} {Y}Enter Facebook username or profile URL{RS}: ").strip()
    if not username:
        bad("No input provided."); pause(); return

    # normalize
    if "facebook.com" in username:
        profile_url = username if username.startswith("http") else "https://" + username
        username    = profile_url.split("facebook.com/")[-1].strip("/").split("?")[0]
    else:
        profile_url = f"https://www.facebook.com/{username}"

    info(f"Checking profile: {W}{profile_url}{RS}")
    print()

    # check availability
    headers  = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    status   = "Unknown"
    verified = False

    try:
        r = requests.get(profile_url, headers=headers, timeout=10, allow_redirects=True)
        if r.status_code == 200:
            status   = "Active / Reachable"
            verified = True
            if "login" in r.url.lower():
                status   = "Private or Login Required"
                verified = False
        elif r.status_code == 404:
            status = "Profile Not Found"
        elif r.status_code == 403:
            status = "Access Denied / Blocked"
        else:
            status = f"HTTP {r.status_code}"
    except requests.exceptions.ConnectionError:
        status = "No Internet Connection"
    except requests.exceptions.Timeout:
        status = "Request Timed Out"
    except Exception as e:
        status = f"Error: {str(e)}"

    divider()
    result_line("Username",    username,     W)
    result_line("Profile URL", profile_url,  C)
    result_line("Status",      status,       G if verified else Y)
    result_line("HTTP Check",  "Completed",  G)
    result_line("Timestamp",   datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), W)
    divider()

    # additional links
    print(f"\n  {C}Related Links:{RS}")
    links = [
        ("Facebook Search",  f"https://www.facebook.com/search/people/?q={username}"),
        ("Google Search",    f"https://www.google.com/search?q=facebook.com/{username}"),
        ("Wayback Machine",  f"https://web.archive.org/web/*/{profile_url}"),
    ]
    for name, url in links:
        print(f"  {G}  →{RS}  {Y}{name:<20}{RS}: {W}{url}{RS}")

    save_history("Profile Checker", f"Username: {username} | Status: {status}")

    if input(f"\n  {Y}Save result? (y/n){RS}: ").lower() == "y":
        fname = f"profile_{username}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(fname, "w") as f:
            f.write(f"FXA-DARK — Profile Checker\n{'='*50}\n")
            f.write(f"Username    : {username}\n")
            f.write(f"Profile URL : {profile_url}\n")
            f.write(f"Status      : {status}\n")
            f.write(f"Timestamp   : {datetime.datetime.now()}\n\n")
            for name, url in links:
                f.write(f"{name}: {url}\n")
        good(f"Saved → {W}{fname}{RS}")

    pause()

# ================================================================
# MODULE 02 — SECURITY CHECKER
# ================================================================

def security_checker():
    print_banner()
    section("02 — SECURITY CHECKER")
    info("Facebook Account Security Checklist")
    divider()

    checklist = [
        ("Two-Factor Authentication (2FA)",
         "2FA adds an extra layer of security beyond your password.",
         "Go to Settings → Security → Two-Factor Authentication → Enable",
         "https://www.facebook.com/security/2fac/setup/intro/"),

        ("Login Alerts",
         "Get notified when someone logs in from a new device or browser.",
         "Go to Settings → Security → Login Alerts → Enable",
         "https://www.facebook.com/settings?tab=security"),

        ("Active Sessions Review",
         "Check where you are currently logged in.",
         "Go to Settings → Security → Where You're Logged In → Review all sessions",
         "https://www.facebook.com/settings?tab=security"),

        ("Password Strength",
         "Use a strong password with letters, numbers and symbols.",
         "Use minimum 12 characters. Mix uppercase, lowercase, numbers and symbols.",
         "https://www.facebook.com/settings?tab=security"),

        ("Trusted Contacts",
         "Set 3-5 trusted friends who can help you recover your account.",
         "Go to Settings → Security → Trusted Contacts → Choose contacts",
         "https://www.facebook.com/settings?tab=security"),

        ("Privacy Shortcuts",
         "Control who can see your profile, posts and information.",
         "Go to Settings → Privacy → Review all settings",
         "https://www.facebook.com/settings?tab=privacy"),

        ("Apps & Websites Access",
         "Remove third-party apps that have access to your account.",
         "Go to Settings → Apps & Websites → Review and remove suspicious apps",
         "https://www.facebook.com/settings?tab=applications"),

        ("Email & Phone Number",
         "Make sure your recovery email and phone are correct.",
         "Go to Settings → Personal Information → Contact Info → Verify",
         "https://www.facebook.com/settings?tab=account"),
    ]

    print(f"\n  {Y}{BD}Security Checklist — Review each item:{RS}\n")

    for i, (title, desc, action, link) in enumerate(checklist, 1):
        print(f"  {M}[{i:02d}]{RS}  {C}{BD}{title}{RS}")
        print(f"       {W}{desc}{RS}")
        print(f"       {G}Action:{RS} {Y}{action}{RS}")
        print(f"       {B}Link  :{RS} {link}")
        print()

    divider()
    score = input(f"  {G}[FXA]{RS} {Y}How many items are you using? (1-8){RS}: ").strip()
    try:
        score_val = int(score)
        percentage = (score_val / 8) * 100
        if percentage >= 75:
            level = f"{G}STRONG ✓{RS}"
        elif percentage >= 50:
            level = f"{Y}MODERATE ⚠{RS}"
        else:
            level = f"{R}WEAK ✗{RS}"
        print(f"\n  {C}Security Score:{RS} {score_val}/8 ({percentage:.0f}%) — {level}")
    except ValueError:
        pass

    save_history("Security Checker", "Account security checklist reviewed")
    pause()

# ================================================================
# MODULE 03 — RECOVERY ASSISTANT
# ================================================================

def recovery_assistant():
    print_banner()
    section("03 — RECOVERY ASSISTANT")
    info("Facebook Account Recovery Assistance")
    divider()

    print(f"\n  {Y}What issue are you facing?{RS}\n")
    options = [
        ("1", "I forgot my password"),
        ("2", "My account was hacked"),
        ("3", "I can't get the login code"),
        ("4", "My account is disabled / banned"),
        ("5", "I lost access to my email and phone"),
        ("6", "My account was reported by others"),
        ("7", "I see a suspicious login"),
    ]
    for key, val in options:
        print(f"  {G}[{key}]{RS}  {C}{val}{RS}")

    choice = input(f"\n  {G}[FXA]{RS} {Y}Select issue (1-7){RS}: ").strip()

    recovery_guides = {
        "1": {
            "title": "Forgot Password — Recovery Steps",
            "steps": [
                "Go to: https://www.facebook.com/login/identify",
                "Enter your email, phone or username",
                "Click 'Search' and find your account",
                "Click 'No longer have access to these?'",
                "Follow the identity verification steps",
                "Reset your password with the code sent",
            ],
            "links": [
                ("Password Reset", "https://www.facebook.com/login/identify"),
                ("Help Center",    "https://www.facebook.com/help/105487009541643"),
            ],
        },
        "2": {
            "title": "Hacked Account — Recovery Steps",
            "steps": [
                "Go to: https://www.facebook.com/hacked",
                "Click 'My Account Is Compromised'",
                "Enter your email or phone number",
                "Follow the security verification steps",
                "Change your password immediately after recovery",
                "Enable Two-Factor Authentication (2FA)",
                "Review all active sessions and log out others",
                "Check for unauthorized apps and remove them",
            ],
            "links": [
                ("Hacked Account", "https://www.facebook.com/hacked"),
                ("Help Center",    "https://www.facebook.com/help/1216349518398524"),
            ],
        },
        "3": {
            "title": "Login Code Issue — Recovery Steps",
            "steps": [
                "Try clicking 'Didn't get a code?' on the login page",
                "Choose an alternative method: SMS, email, or authenticator app",
                "If using 2FA, use your backup codes (saved when you enabled 2FA)",
                "If none works, go to: https://www.facebook.com/login/identify",
                "Use 'Trusted contacts' recovery option",
                "Submit identity verification if prompted",
            ],
            "links": [
                ("Login Help",     "https://www.facebook.com/login/identify"),
                ("2FA Help",       "https://www.facebook.com/help/148233965234825"),
            ],
        },
        "4": {
            "title": "Disabled/Banned Account — Recovery Steps",
            "steps": [
                "Go to: https://www.facebook.com/help/contact/260749603972907",
                "Fill out the account recovery/appeal form",
                "Provide your full name exactly as on your account",
                "Upload a valid government-issued photo ID",
                "Explain clearly why you believe the disable was a mistake",
                "Wait for Facebook's response (usually 1-3 business days)",
                "Check your email for any updates from Facebook",
            ],
            "links": [
                ("Appeal Form",    "https://www.facebook.com/help/contact/260749603972907"),
                ("Disabled Help",  "https://www.facebook.com/help/103873106370583"),
            ],
        },
        "5": {
            "title": "Lost Email & Phone Access — Recovery Steps",
            "steps": [
                "Go to: https://www.facebook.com/login/identify",
                "Find your account using your name or username",
                "Click 'No longer have access to these?'",
                "Click 'I don't have access to these'",
                "Enter a new email address you currently have access to",
                "Facebook will guide you through identity verification",
                "You may need to upload a government ID",
                "Wait for account review (can take several days)",
            ],
            "links": [
                ("Recovery Page",  "https://www.facebook.com/login/identify"),
                ("Identity Form",  "https://www.facebook.com/help/contact/183000765122339"),
            ],
        },
        "6": {
            "title": "Reported Account — Recovery Steps",
            "steps": [
                "Check your email for any notice from Facebook",
                "If content was removed, review Community Standards",
                "Go to Support Inbox: https://www.facebook.com/support",
                "Click on the notification about your account",
                "Click 'Disagree with Decision' if you believe it's wrong",
                "Follow the instructions to appeal the decision",
                "Avoid posting content that violates Community Standards",
            ],
            "links": [
                ("Support Inbox",  "https://www.facebook.com/support"),
                ("Appeal Form",    "https://www.facebook.com/help/contact/"),
                ("Standards",      "https://transparency.fb.com/policies/community-standards/"),
            ],
        },
        "7": {
            "title": "Suspicious Login — Recovery Steps",
            "steps": [
                "Go to Settings → Security → Where You're Logged In",
                "Click 'Log Out Of All Sessions' immediately",
                "Change your password right away",
                "Enable Two-Factor Authentication (2FA)",
                "Check for unrecognized apps and remove them",
                "Review your profile for any unauthorized changes",
                "Alert your friends if anything was posted without your knowledge",
                "Report to Facebook if the account was accessed without permission",
            ],
            "links": [
                ("Security Settings", "https://www.facebook.com/settings?tab=security"),
                ("Help Center",       "https://www.facebook.com/help/"),
            ],
        },
    }

    if choice not in recovery_guides:
        bad("Invalid choice."); pause(); return

    guide = recovery_guides[choice]
    print(f"\n  {M}╔{'═' * 48}╗{RS}")
    print(f"  {M}║{RS}  {C}{BD}{guide['title']:<46}{RS}  {M}║{RS}")
    print(f"  {M}╚{'═' * 48}╝{RS}\n")

    print(f"  {Y}{BD}Step-by-Step Guide:{RS}\n")
    for i, step in enumerate(guide["steps"], 1):
        print(f"  {G}  {i}.{RS} {W}{step}{RS}")
        time.sleep(0.1)

    print(f"\n  {Y}{BD}Official Links:{RS}\n")
    for name, url in guide["links"]:
        print(f"  {G}  →{RS}  {C}{name:<20}{RS}: {B}{url}{RS}")

    save_history("Recovery Assistant", f"Issue: {guide['title']}")
    pause()

# ================================================================
# MODULE 04 — REPORT ASSISTANT
# ================================================================

def report_assistant():
    print_banner()
    section("04 — REPORT ASSISTANT")
    info("Official Facebook Reporting Guide")
    divider()

    print(f"\n  {Y}What do you want to report?{RS}\n")
    report_types = [
        ("1",  "Fake Profile / Impersonation"),
        ("2",  "Hacked Account (someone hacked my account)"),
        ("3",  "Harassment or Bullying"),
        ("4",  "Hate Speech or Violent Content"),
        ("5",  "Scam or Fraudulent Activity"),
        ("6",  "Inappropriate Photos or Videos"),
        ("7",  "Spam Account"),
        ("8",  "Underage User"),
        ("9",  "Intellectual Property Violation"),
        ("10", "Dangerous Organization"),
    ]
    for key, val in report_types:
        print(f"  {G}[{key:>2}]{RS}  {C}{val}{RS}")

    choice = input(f"\n  {G}[FXA]{RS} {Y}Select report type (1-10){RS}: ").strip()

    report_guides = {
        "1": {
            "title": "Fake Profile / Impersonation",
            "steps": [
                "Go to the fake profile page",
                "Click the three dots (•••) on their cover photo",
                "Select 'Find Support or Report Profile'",
                "Choose 'Pretending to Be Someone'",
                "Select who they are pretending to be (you, a friend, celebrity, etc.)",
                "Submit the report",
                "If impersonating you, provide your ID for faster review",
            ],
            "form": "https://www.facebook.com/help/contact/295309487309948",
            "help": "https://www.facebook.com/help/167722253287296",
        },
        "2": {
            "title": "Hacked Account",
            "steps": [
                "Go to: https://www.facebook.com/hacked",
                "Click 'Someone Got Into My Account'",
                "Follow the step-by-step security recovery process",
                "Change your password and enable 2FA",
            ],
            "form": "https://www.facebook.com/hacked",
            "help": "https://www.facebook.com/help/1216349518398524",
        },
        "3": {
            "title": "Harassment or Bullying",
            "steps": [
                "Go to the content (post, comment, or message) being used to harass",
                "Click the three dots or report icon",
                "Choose 'Harassment or Bullying'",
                "Specify if it's targeting you or someone else",
                "Submit with any additional details",
                "Block the person after reporting",
            ],
            "form": "https://www.facebook.com/help/contact/274459462613911",
            "help": "https://www.facebook.com/help/166722346721069",
        },
        "4": {
            "title": "Hate Speech or Violent Content",
            "steps": [
                "Find the post, photo or video with the content",
                "Click the three dots in the top right of the post",
                "Select 'Find Support or Report Post'",
                "Choose 'Hate Speech' or 'Violence'",
                "Select the specific type",
                "Submit the report",
            ],
            "form": "https://www.facebook.com/help/contact/212357165556247",
            "help": "https://www.facebook.com/help/212357165556247",
        },
        "5": {
            "title": "Scam or Fraudulent Activity",
            "steps": [
                "Find the post or account involved in the scam",
                "Click three dots → 'Find Support or Report'",
                "Choose 'Scam or Fraud'",
                "Provide as much detail as possible",
                "Save any screenshots as evidence before reporting",
                "Also report to your local cybercrime authority",
            ],
            "form": "https://www.facebook.com/help/contact/1216349518398524",
            "help": "https://www.facebook.com/help/1216349518398524",
        },
        "6": {
            "title": "Inappropriate Photos or Videos",
            "steps": [
                "Click on the photo or video",
                "Click the three dots or Options button",
                "Choose 'Find Support or Report Photo/Video'",
                "Select the most appropriate category",
                "Submit the report",
            ],
            "form": "https://www.facebook.com/help/contact/387847474972035",
            "help": "https://www.facebook.com/help/387847474972035",
        },
        "7": {
            "title": "Spam Account",
            "steps": [
                "Go to the spam account's profile",
                "Click three dots → 'Find Support or Report Profile'",
                "Select 'Spam'",
                "Submit the report",
                "Block the account to prevent further contact",
            ],
            "form": "https://www.facebook.com/help/contact/",
            "help": "https://www.facebook.com/help/",
        },
        "8": {
            "title": "Underage User",
            "steps": [
                "Go to the underage person's profile",
                "Click three dots → 'Find Support or Report Profile'",
                "Choose 'This Profile is Pretending to Be Someone or Is Fake'",
                "Or use the dedicated underage reporting form",
                "Provide any evidence you have about their real age",
            ],
            "form": "https://www.facebook.com/help/contact/209046679279097",
            "help": "https://www.facebook.com/help/157793540954833",
        },
        "9": {
            "title": "Intellectual Property Violation",
            "steps": [
                "Use Facebook's official IP Report Form",
                "Provide your contact information",
                "Describe the original content and the infringing content",
                "Provide URLs of both the original and the infringing content",
                "Sign and submit the form",
            ],
            "form": "https://www.facebook.com/help/contact/634636770043106",
            "help": "https://www.facebook.com/help/intellectual_property",
        },
        "10": {
            "title": "Dangerous Organization",
            "steps": [
                "Find the page, group or profile of the dangerous organization",
                "Click three dots → 'Find Support or Report'",
                "Select 'Terrorism' or 'Organized Crime'",
                "Provide as much detail as possible",
                "Submit the report",
            ],
            "form": "https://www.facebook.com/help/contact/",
            "help": "https://www.facebook.com/help/478748315973411",
        },
    }

    if choice not in report_guides:
        bad("Invalid choice."); pause(); return

    guide = report_guides[choice]
    print(f"\n  {M}╔{'═' * 48}╗{RS}")
    print(f"  {M}║{RS}  {C}{BD}{guide['title']:<46}{RS}  {M}║{RS}")
    print(f"  {M}╚{'═' * 48}╝{RS}\n")

    print(f"  {Y}{BD}How to Report:{RS}\n")
    for i, step in enumerate(guide["steps"], 1):
        print(f"  {G}  {i}.{RS} {W}{step}{RS}")
        time.sleep(0.1)

    print(f"\n  {Y}{BD}Official Links:{RS}\n")
    print(f"  {G}  →{RS}  {C}{'Report Form':<20}{RS}: {B}{guide['form']}{RS}")
    print(f"  {G}  →{RS}  {C}{'Help Center':<20}{RS}: {B}{guide['help']}{RS}")

    save_history("Report Assistant", f"Report type: {guide['title']}")
    pause()

# ================================================================
# MODULE 05 — LINK VALIDATOR
# ================================================================

def link_validator():
    print_banner()
    section("05 — LINK VALIDATOR")
    info("Facebook URL Verification & Analysis")
    divider()

    url = input(f"\n  {G}[FXA]{RS} {Y}Enter Facebook URL to verify{RS}: ").strip()
    if not url:
        bad("No URL entered."); pause(); return

    if not url.startswith("http"):
        url = "https://" + url

    info(f"Validating: {W}{url}{RS}")
    print()

    # Analysis
    result = {
        "URL":           url,
        "Protocol":      "HTTPS" if url.startswith("https") else "HTTP",
        "Domain":        "",
        "Path":          "",
        "Is Facebook":   "No",
        "URL Type":      "Unknown",
        "Safe":          "Unknown",
        "HTTP Status":   "Unknown",
        "Final URL":     "",
    }

    # Parse URL
    from urllib.parse import urlparse
    parsed = urlparse(url)
    result["Domain"] = parsed.netloc
    result["Path"]   = parsed.path

    # Check if Facebook domain
    fb_domains = [
        "facebook.com", "www.facebook.com", "m.facebook.com",
        "fb.com", "web.facebook.com", "business.facebook.com",
        "messenger.com", "www.messenger.com",
    ]
    is_fb = any(d in result["Domain"] for d in fb_domains)
    result["Is Facebook"] = "Yes ✓" if is_fb else "No ✗ (Not a Facebook domain)"

    # Determine URL type
    path = result["Path"]
    if "/groups/" in path:
        result["URL Type"] = "Facebook Group"
    elif "/events/" in path:
        result["URL Type"] = "Facebook Event"
    elif "/pages/" in path or "/pg/" in path:
        result["URL Type"] = "Facebook Page"
    elif "/marketplace/" in path:
        result["URL Type"] = "Facebook Marketplace"
    elif "/watch/" in path or "/videos/" in path:
        result["URL Type"] = "Facebook Video"
    elif "/photo" in path or "/photos/" in path:
        result["URL Type"] = "Facebook Photo"
    elif "/posts/" in path or "/permalink/" in path:
        result["URL Type"] = "Facebook Post"
    elif "/profile.php" in path or (path.count("/") == 1 and len(path) > 2):
        result["URL Type"] = "Facebook Profile"
    elif path in ["/", ""]:
        result["URL Type"] = "Facebook Homepage"
    else:
        result["URL Type"] = "Facebook Page / Unknown"

    # Suspicious indicators
    suspicious = []
    if not is_fb:
        suspicious.append("Domain is not Facebook")
    if "login" in url.lower() and "facebook.com" not in url.lower():
        suspicious.append("Fake login page suspected")
    if any(x in url for x in [".tk", ".ml", ".ga", ".cf", ".gq"]):
        suspicious.append("Suspicious free domain TLD")
    if url.count("@") > 0:
        suspicious.append("URL contains @ symbol (phishing indicator)")
    if len(url) > 200:
        suspicious.append("URL is unusually long")

    result["Safe"] = "Looks Safe ✓" if not suspicious else f"Suspicious ⚠ ({', '.join(suspicious)})"

    # HTTP check
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=8, allow_redirects=True)
        result["HTTP Status"] = str(r.status_code)
        result["Final URL"]   = r.url
    except requests.exceptions.ConnectionError:
        result["HTTP Status"] = "Connection Error"
    except requests.exceptions.Timeout:
        result["HTTP Status"] = "Timeout"
    except Exception as e:
        result["HTTP Status"] = f"Error: {str(e)}"

    divider()
    for label, value in result.items():
        col = G if "✓" in str(value) else (R if "✗" in str(value) or "Suspicious" in str(value) else W)
        result_line(label, value, col)
    divider()

    if suspicious:
        print(f"\n  {R}{BD}⚠ Suspicious Indicators Found:{RS}")
        for s in suspicious:
            print(f"  {R}  •{RS} {Y}{s}{RS}")

    save_history("Link Validator", f"URL: {url[:50]} | Safe: {result['Safe']}")
    pause()

# ================================================================
# MODULE 06 — PUBLIC INFO CHECKER
# ================================================================

def public_info_checker():
    print_banner()
    section("06 — PUBLIC INFO CHECKER")
    info("Available Public Information Check")
    divider()

    username = input(f"\n  {G}[FXA]{RS} {Y}Enter Facebook username or profile URL{RS}: ").strip()
    if not username:
        bad("No input."); pause(); return

    if "facebook.com/" in username:
        username = username.split("facebook.com/")[-1].strip("/").split("?")[0]

    profile_url = f"https://www.facebook.com/{username}"
    info(f"Checking public info for: {W}{username}{RS}")
    print()

    # Generate public information search links
    public_links = {
        "Profile Page":        f"https://www.facebook.com/{username}",
        "About Section":       f"https://www.facebook.com/{username}/about",
        "Photos":              f"https://www.facebook.com/{username}/photos",
        "Videos":              f"https://www.facebook.com/{username}/videos",
        "Friends List":        f"https://www.facebook.com/{username}/friends",
        "Groups":              f"https://www.facebook.com/{username}/groups",
        "Likes / Pages":       f"https://www.facebook.com/{username}/likes",
        "Events":              f"https://www.facebook.com/{username}/events",
        "Sport/Music":         f"https://www.facebook.com/{username}/about_sports",
        "Google Cache":        f"https://webcache.googleusercontent.com/search?q=cache:facebook.com/{username}",
        "Google Search":       f"https://www.google.com/search?q=facebook.com/{username}",
        "Bing Search":         f"https://www.bing.com/search?q=facebook.com/{username}",
        "Wayback Machine":     f"https://web.archive.org/web/*/facebook.com/{username}",
        "Social Searcher":     f"https://www.social-searcher.com/social-buzz/?q5=facebook.com/{username}",
    }

    divider()
    print(f"  {Y}{BD}Public Access Links for: {W}{username}{RS}\n")

    categories = {
        "Direct Facebook Links": list(public_links.items())[:9],
        "External Research":     list(public_links.items())[9:],
    }

    for category, links in categories.items():
        print(f"  {M}{BD}{category}:{RS}")
        for name, link in links:
            print(f"  {G}  →{RS}  {C}{name:<24}{RS}: {B}{link}{RS}")
        print()

    divider()

    # What is typically public on Facebook
    print(f"  {Y}{BD}Typically Public Information on Facebook:{RS}\n")
    public_info = [
        "Profile picture and cover photo",
        "Name (always public)",
        "Profile introduction / bio",
        "Public posts and shares",
        "Pages and groups followed (if public)",
        "Public events attended",
        "Profile creation date (approximate)",
        "Current city (if set to public)",
        "Employer and education (if set to public)",
    ]
    private_info = [
        "Email address (always private)",
        "Phone number (always private)",
        "Private posts and messages",
        "Friends-only content",
        "Date of birth (can be hidden)",
        "Location history",
        "Private groups",
        "Direct messages",
    ]

    print(f"  {G}  Typically Public:{RS}")
    for item in public_info:
        print(f"  {G}  ✓{RS}  {W}{item}{RS}")
    print()
    print(f"  {R}  Typically Private:{RS}")
    for item in private_info:
        print(f"  {R}  ✗{RS}  {W}{item}{RS}")

    divider()
    save_history("Public Info Checker", f"Username: {username}")

    if input(f"\n  {Y}Save all links? (y/n){RS}: ").lower() == "y":
        fname = f"pubinfo_{username}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(fname, "w") as f:
            f.write(f"FXA-DARK — Public Info Checker\n{'='*50}\n")
            f.write(f"Username: {username}\n")
            f.write(f"Date    : {datetime.datetime.now()}\n\n")
            for name, link in public_links.items():
                f.write(f"{name:<26}: {link}\n")
        good(f"Saved → {W}{fname}{RS}")

    pause()

# ================================================================
# MODULE 07 — LOGIN SECURITY GUIDE
# ================================================================

def login_security_guide():
    print_banner()
    section("07 — LOGIN SECURITY GUIDE")
    info("Secure Login Instructions for Facebook")
    divider()

    guides = [
        {
            "title": "🔑 Password Best Practices",
            "tips": [
                "Use at least 12 characters in your password",
                "Mix UPPERCASE, lowercase, numbers and symbols (!@#$%)",
                "Never use your name, birthday or phone number as password",
                "Use a different password for each account",
                "Change your password every 3-6 months",
                "Use a password manager (Bitwarden, 1Password) to remember passwords",
                "Never share your password with anyone — not even friends or family",
            ],
        },
        {
            "title": "📱 Two-Factor Authentication (2FA)",
            "tips": [
                "Enable 2FA from: Settings → Security → Two-Factor Authentication",
                "Use an authenticator app (Google Authenticator, Authy) instead of SMS",
                "Save your backup codes in a secure offline location",
                "Enable 2FA on your email account too",
                "If 2FA codes stop working, check your phone's date and time settings",
                "Never share your 2FA code with anyone",
            ],
        },
        {
            "title": "🌐 Safe Browsing Habits",
            "tips": [
                "Always check the URL: it must be facebook.com (not faceb00k.com etc.)",
                "Look for the padlock icon (HTTPS) in the browser address bar",
                "Never log in to Facebook on shared or public computers",
                "Always log out after using Facebook on devices that aren't yours",
                "Use private/incognito mode on shared devices",
                "Don't click login links from emails or messages — go directly to facebook.com",
                "Use a VPN when connecting to public WiFi",
            ],
        },
        {
            "title": "📧 Email Security",
            "tips": [
                "Use a strong, unique password for your email account too",
                "Enable 2FA on your email account",
                "Official Facebook emails only come from @facebookmail.com or @facebook.com",
                "Never click links in suspicious emails claiming to be from Facebook",
                "Check the actual sender email address, not just the display name",
                "Report phishing emails to phish@fb.com",
            ],
        },
        {
            "title": "📱 Mobile Security",
            "tips": [
                "Keep your Facebook app updated to the latest version",
                "Use a PIN, fingerprint or face lock on your phone",
                "Only install Facebook from Google Play Store or Apple App Store",
                "Review app permissions: Facebook shouldn't need access to unrelated features",
                "Enable 'Login Alerts' to get notified of new logins",
                "If your phone is lost or stolen, log out remotely from Settings",
            ],
        },
        {
            "title": "🔒 Account Access Control",
            "tips": [
                "Regularly check 'Where You're Logged In' under Security Settings",
                "Remove old sessions from devices you no longer use",
                "Review third-party apps that have access to your account",
                "Remove apps you don't recognize or no longer use",
                "Set up Trusted Contacts for account recovery",
                "Review your Privacy settings regularly",
            ],
        },
    ]

    for guide in guides:
        print(f"\n  {C}{BD}{guide['title']}{RS}\n")
        for tip in guide["tips"]:
            print(f"  {G}  •{RS}  {W}{tip}{RS}")
        time.sleep(0.1)

    divider()
    print(f"\n  {Y}{BD}Quick Action Links:{RS}\n")
    quick_links = [
        ("Security Settings",  "https://www.facebook.com/settings?tab=security"),
        ("Privacy Settings",   "https://www.facebook.com/settings?tab=privacy"),
        ("Password Change",    "https://www.facebook.com/settings?tab=security"),
        ("2FA Setup",          "https://www.facebook.com/security/2fac/setup/intro/"),
        ("Active Sessions",    "https://www.facebook.com/settings?tab=security"),
        ("Trusted Contacts",   "https://www.facebook.com/settings?tab=security"),
    ]
    for name, url in quick_links:
        print(f"  {G}  →{RS}  {C}{name:<24}{RS}: {B}{url}{RS}")

    save_history("Login Security Guide", "Security guide reviewed")
    pause()

# ================================================================
# MODULE 08 — ACTIVITY HISTORY
# ================================================================

def activity_history():
    print_banner()
    section("08 — ACTIVITY HISTORY")
    info("History of your FXA-DARK tool usage")
    divider()

    history = load_history()

    if not history:
        warn("No history found. Use the tool's features to build history.")
        pause()
        return

    print(f"\n  {Y}Total Records: {G}{len(history)}{RS}\n")

    print(f"  {M}{'─' * 60}{RS}")
    print(f"  {C}{'#':<5} {'Action':<24} {'Detail':<20} {'Timestamp':<20}{RS}")
    print(f"  {M}{'─' * 60}{RS}")

    for i, entry in enumerate(reversed(history[-20:]), 1):
        action    = entry.get("action",    "")[:22]
        detail    = entry.get("detail",    "")[:18]
        timestamp = entry.get("timestamp", "")

        print(f"  {G}{i:<5}{RS} {W}{action:<24}{RS} {Y}{detail:<20}{RS} {C}{timestamp}{RS}")

    print(f"  {M}{'─' * 60}{RS}")

    if len(history) > 20:
        info(f"Showing last 20 of {len(history)} records.")

    print(f"\n  {Y}Options:{RS}")
    print(f"  {G}[1]{RS} Export history to file")
    print(f"  {G}[2]{RS} Clear all history")
    print(f"  {G}[0]{RS} Back to menu")

    choice = input(f"\n  {G}[FXA]{RS} {Y}Select{RS}: ").strip()

    if choice == "1":
        fname = f"fxa_history_export_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(fname, "w") as f:
            f.write(f"FXA-DARK — Activity History Export\n{'='*50}\n")
            f.write(f"Exported: {datetime.datetime.now()}\n\n")
            for i, entry in enumerate(history, 1):
                f.write(f"[{i:03d}] {entry.get('timestamp','')}\n")
                f.write(f"      Action : {entry.get('action','')}\n")
                f.write(f"      Detail : {entry.get('detail','')}\n\n")
        good(f"Exported → {W}{fname}{RS}")

    elif choice == "2":
        confirm = input(f"  {R}Are you sure? This cannot be undone. (yes/no){RS}: ").strip().lower()
        if confirm == "yes":
            with open(HISTORY_FILE, "w") as f:
                json.dump([], f)
            good("History cleared.")
        else:
            info("Cancelled.")

    pause()

# ================================================================
# MODULE 09 — SETTINGS
# ================================================================

def settings():
    print_banner()
    section("09 — SETTINGS")
    info("Language and Configuration")
    divider()

    cfg = load_settings()

    while True:
        print(f"\n  {Y}{BD}Current Settings:{RS}\n")
        result_line("Language",   cfg.get("language",  "English"), G)
        result_line("Theme",      cfg.get("theme",     "Dark"),    G)
        result_line("Auto Save",  str(cfg.get("auto_save", True)), G)
        result_line("Developer",  cfg.get("developer", "ASHIKUR FXA"), W)
        result_line("Version",    cfg.get("version",   "1.0"),    W)

        print(f"\n  {Y}Options:{RS}")
        print(f"  {G}[1]{RS} Change Language")
        print(f"  {G}[2]{RS} Change Theme")
        print(f"  {G}[3]{RS} Toggle Auto Save")
        print(f"  {G}[4]{RS} Reset to Default")
        print(f"  {G}[0]{RS} Back to Menu")

        choice = input(f"\n  {G}[FXA]{RS} {Y}Select{RS}: ").strip()

        if choice == "1":
            print(f"\n  {Y}Available Languages:{RS}")
            langs = ["English", "Bangla (বাংলা)", "Hindi (हिंदी)", "Arabic (عربي)"]
            for i, lang in enumerate(langs, 1):
                print(f"  {G}[{i}]{RS} {lang}")
            lang_choice = input(f"  {G}[FXA]{RS} {Y}Select{RS}: ").strip()
            lang_map = {"1": "English", "2": "Bangla", "3": "Hindi", "4": "Arabic"}
            if lang_choice in lang_map:
                cfg["language"] = lang_map[lang_choice]
                save_settings(cfg)
                good(f"Language set to: {cfg['language']}")

        elif choice == "2":
            print(f"\n  {Y}Available Themes:{RS}")
            themes = ["Dark", "Light", "Purple", "Red"]
            for i, theme in enumerate(themes, 1):
                print(f"  {G}[{i}]{RS} {theme}")
            theme_choice = input(f"  {G}[FXA]{RS} {Y}Select{RS}: ").strip()
            theme_map = {"1": "Dark", "2": "Light", "3": "Purple", "4": "Red"}
            if theme_choice in theme_map:
                cfg["theme"] = theme_map[theme_choice]
                save_settings(cfg)
                good(f"Theme set to: {cfg['theme']}")

        elif choice == "3":
            cfg["auto_save"] = not cfg.get("auto_save", True)
            save_settings(cfg)
            status = "Enabled" if cfg["auto_save"] else "Disabled"
            good(f"Auto Save {status}")

        elif choice == "4":
            cfg = DEFAULT_SETTINGS.copy()
            save_settings(cfg)
            good("Settings reset to default.")

        elif choice == "0":
            break

        else:
            warn("Invalid option.")

    pause()

# ================================================================
# MODULE 10 — ABOUT DEVELOPER
# ================================================================

def about_developer():
    print_banner()
    section("10 — ABOUT DEVELOPER")
    divider()

    about_text = f"""
  {M}{BD}╔{'═' * 50}╗{RS}
  {M}║{RS}  {Y}{BD}{'FXA-DARK — About Developer':^48}{RS}  {M}║{RS}
  {M}╠{'═' * 50}╣{RS}

  {C}  Developer   :{RS}  {W}{BD}ASHIKUR FXA{RS}
  {C}  Username     :{RS}  {W}@ashikurfxa{RS}
  {C}  Platform     :{RS}  {W}GitHub | Telegram | Facebook{RS}
  {C}  Specialty    :{RS}  {W}Python | Bash | OSINT | Security Tools{RS}
  {C}  GitHub       :{RS}  {B}github.com/ashikurfxa-tech{RS}

  {M}{'─' * 52}{RS}

  {Y}{BD}  About FXA-DARK:{RS}
  {W}  FXA-DARK is a free, open-source educational tool
  designed to help users understand Facebook security,
  profile verification, account recovery, and digital
  safety practices.{RS}

  {M}{'─' * 52}{RS}

  {Y}{BD}  Project Details:{RS}
  {C}  Name        :{RS}  {W}FXA-DARK{RS}
  {C}  Version     :{RS}  {W}1.0{RS}
  {C}  Language    :{RS}  {W}Python 3 + Bash{RS}
  {C}  Platform    :{RS}  {W}Android Termux / Linux{RS}
  {C}  License     :{RS}  {W}MIT — Educational Use Only{RS}
  {C}  Repository  :{RS}  {B}github.com/ashikurfxa-tech/FXA-DARK{RS}

  {M}{'─' * 52}{RS}

  {Y}{BD}  Connect:{RS}
  {G}  →{RS}  {C}GitHub    :{RS}  {B}github.com/ashikurfxa-tech{RS}
  {G}  →{RS}  {C}Telegram  :{RS}  {B}t.me/ashikurfxa{RS}
  {G}  →{RS}  {C}Facebook  :{RS}  {B}facebook.com/ashikurfxa{RS}

  {M}{'─' * 52}{RS}

  {R}{BD}  Disclaimer:{RS}
  {W}  This tool is for EDUCATIONAL PURPOSE ONLY.
  The developer is not responsible for any misuse.
  Always use responsibly and legally.{RS}

  {M}╚{'═' * 50}╝{RS}
"""
    print(about_text)

    save_history("About Developer", "Viewed developer info")
    pause()

# ================================================================
# MAIN LOOP
# ================================================================

ACTION_MAP = {
    "01": profile_checker,
    "1":  profile_checker,
    "02": security_checker,
    "2":  security_checker,
    "03": recovery_assistant,
    "3":  recovery_assistant,
    "04": report_assistant,
    "4":  report_assistant,
    "05": link_validator,
    "5":  link_validator,
    "06": public_info_checker,
    "6":  public_info_checker,
    "07": login_security_guide,
    "7":  login_security_guide,
    "08": activity_history,
    "8":  activity_history,
    "09": settings,
    "9":  settings,
    "10": about_developer,
}

def main():
    print_banner()
    slow_print(f"  {C}Initializing FXA-DARK v1.0...{RS}", delay=0.02)
    time.sleep(0.5)
    slow_print(f"  {G}All systems ready. Welcome, ASHIKUR FXA.{RS}", delay=0.02)
    time.sleep(0.8)

    while True:
        print_banner()
        print_menu()

        choice = input(f"  {G}  Option{RS}: ").strip()

        if choice in ("00", "0"):
            clear()
            print(f"\n  {M}╔{'═' * 40}╗{RS}")
            print(f"  {M}║{RS}  {Y}Thank you for using FXA-DARK!{RS}      {M}║{RS}")
            print(f"  {M}║{RS}  {C}Developed by ASHIKUR FXA{RS}            {M}║{RS}")
            print(f"  {M}║{RS}  {G}Stay safe. Stay ethical.{RS}            {M}║{RS}")
            print(f"  {M}╚{'═' * 40}╝{RS}\n")
            sys.exit(0)

        if choice in ACTION_MAP:
            ACTION_MAP[choice]()
        else:
            warn("Invalid option. Please enter 01-10 or 00 to exit.")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {R}[ CTRL+C — Exiting FXA-DARK ]{RS}\n")
        sys.exit(0)
