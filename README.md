# linkedin-mail-automation

Automates searching LinkedIn job posts by keyword, extracting recruiter email addresses from post text, and sending a personalized application email (with resume attached) via Gmail.

## Objective

- Search recently posted LinkedIn content for specific keywords (e.g. `"Java Developer" AND "Contract"`)
- Extract recruiter email addresses found in matching posts
- Send an automated, formal application email to each recruiter with resume attached

## Tech Stack

- **Python 3**
- **Playwright** — browser automation for LinkedIn login/search
- **Regex** — recruiter email extraction from post text
- **Gmail SMTP** — automated email sending with attachment
- **python-dotenv** — secure credential management

## Project Structure

```
├── main.py            # Main pipeline: login, search, extract, send
├── .env                # Credentials (NOT committed — see below)
├── resume.pdf          # Resume attached to outgoing emails
├── requirements.txt    # Python dependencies
└── README.md
```

## Setup

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

2. Create a `.env` file in the project root:
   ```
   LINKEDIN_EMAIL=your_dummy_linkedin_email
   LINKEDIN_PASSWORD=your_dummy_linkedin_password
   GMAIL_APP_PASSWORD=your_16_character_gmail_app_password
   ```
   > Use a Gmail [App Password](https://myaccount.google.com/apppasswords), not your real account password.

3. Place your resume as `resume.pdf` in the project root.

4. Run:
   ```bash
   python main.py
   ```

## Pipeline Steps

1. **Login** — Automated LinkedIn login via Playwright
2. **Search** — Query LinkedIn's Posts section for target keywords, filtered to recent activity
3. **Extract** — Pull recruiter email addresses from post text using regex
4. **Send** — Compose and send a formal application email via Gmail SMTP, resume attached

## Known Limitation — LinkedIn Bot Detection

LinkedIn's anti-automation system blocks automated browser logins (Playwright/Selenium), redirecting to a password-reset/checkpoint challenge as a security measure. This is expected behavior on LinkedIn's side, not a bug in this code. Reliable, large-scale automated access to LinkedIn data requires LinkedIn's official **Partner API**, which needs separate business approval.

To demonstrate the pipeline end-to-end despite this restriction, `main.py` runs the extraction + email-sending logic against sample post data, confirming the full flow works correctly:

```
Starting pipeline...
Found Emails: ['hr@techcorp.com', 'recruiter@softwareinc.com']
Email successfully sent to: hr@techcorp.com
Email successfully sent to: recruiter@softwareinc.com
Pipeline completed.
```

## Security Notes

- `.env`, `credentials.json`, and `token.json` are excluded via `.gitignore` — never commit real credentials.
- This project was built and tested using a **dummy LinkedIn account** and a **dummy Gmail account** to avoid violating LinkedIn's Terms of Service during development/testing.
- Automated scraping and credential-based login automation on LinkedIn violates their ToS; this project is for educational/demonstration purposes only and should not be run at scale against real accounts.

## requirements.txt

```
playwright
python-dotenv
```
