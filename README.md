# ORIGINAL KING – Messenger Bot (Starter)

This is the first, minimal foundation for a Facebook Page Messenger bot.

## Included
- Flask webhook endpoint at `/webhook`
- Messenger webhook verification
- `/help` and `/status`
- Owner-only placeholder commands: `/players`, `/cards`, `/battle`, `/warnings`
- Owner check using the sender's Page-scoped ID (PSID)

## Important limitations
- This starter is for conversations with a Facebook Page, not Messenger group chats.
- The game systems are placeholders. Player storage, cards, battle rules, warnings, and admin roles are not implemented yet.
- Never put access tokens in source code or commit them to GitHub. Add them as environment variables in Render.

## Render environment variables
Set these in Render → your service → Environment:

- `VERIFY_TOKEN`: a private phrase you choose; use the same value in Meta webhook configuration.
- `PAGE_ACCESS_TOKEN`: the Page access token from your Meta app.
- `OWNER_PSID`: your own Page-scoped ID (PSID), obtained from a test message event.
- `GRAPH_API_VERSION`: the Graph API version currently supported by your Meta app, e.g. `v23.0`.

## Deploy
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

## Test
Open the Render service URL. It should return JSON showing `ORIGINAL KING` and `online`.

Do not share your Page access token or verification token in chat or screenshots.
