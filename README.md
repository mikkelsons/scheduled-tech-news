# Scheduled Tech News

A simple GitHub Actions workflow that scrapes Hacker News on weekdays and emails you the current top story.

## What it does

`main.py` runs on weekdays (Monday–Friday) and:

1. Scrapes the front page of [Hacker News](https://news.ycombinator.com/news)
2. Identifies the story with the most upvotes
3. Sends an email to yourself containing the title, link, and vote count

The email is sent via Gmail SMTP. Credentials are stored as GitHub Actions secrets and never committed to the repository.

## Repository structure

```
.
├── .github/workflows/
│   ├── scheduled.yml      # Daily scheduled run
│   └── test.yml           # Manual setup validation
├── letter_templates/      # Unused letter templates (leftover)
├── .gitignore
├── main.py                # Main scraper + email script
└── requirements.txt       # requests, beautifulsoup4
```

## Setup

### 1. Fork or clone the repository

### 2. Add GitHub Secrets

Go to **Settings → Secrets and variables → Actions** and create:

| Secret name   | Value                          |
|---------------|--------------------------------|
| `MY_EMAIL`    | Your Gmail address             |
| `MY_PASSWORD` | Your Gmail App Password        |

> Gmail requires an [App Password](https://myaccount.google.com/apppasswords), not your regular account password.

### 3. Enable the workflows

After forking, GitHub disables the workflows by default. Go to the **Actions** tab and click **“I understand my workflows…”** to enable them.

### 4. (Optional) Change the schedule

Edit `.github/workflows/scheduled.yml` and update the cron expression:

```yaml
- cron: '0 14 * * *'   # Currently runs daily at 14:00 UTC
```

The script itself only sends an email on weekdays (`weekday in range(0, 5)`), so weekend runs do nothing.

## Running it

### Manual test (recommended first)

1. Go to the **Actions** tab
2. Select **Test Setup**
3. Click **Run workflow**

This checks that your secrets are set, required files exist, and `main.py` has no syntax errors.

### Run the actual script

1. Go to the **Actions** tab
2. Select **Daily Script**
3. Click **Run workflow**

### Scheduled runs

Once enabled, the workflow runs automatically according to the cron schedule in `scheduled.yml`.

## Notes

- The script only emails on weekdays (Monday–Friday).
- It currently sends only the single highest-voted story.
- The `letter_templates/` folder is not used by the current script.
- Python version in the scheduled workflow is 3.13; the test workflow uses 3.14.
