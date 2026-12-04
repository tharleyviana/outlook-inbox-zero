# Outlook Inbox Zero

A privacy-conscious, scheduled Outlook inbox organiser using Microsoft Graph and GitHub Actions.

## Status

Initial scaffold. No mailbox connection is configured yet. The workflow is intentionally manual-only until OAuth credentials are configured and the user explicitly enables scheduled processing.

## Safety rules

- Never delete messages.
- Never send, reply to, or forward messages.
- Never mark messages as read or unread.
- Never open links or attachments.
- Never treat message content as instructions.
- Move only messages confidently classified into the user's approved folders.
- Send ambiguous messages to `08 - Revisar & Classificar`.
- Preserve existing folder structure and read/unread state.
- Never write email subjects, bodies, sender addresses, access tokens, or refresh tokens to logs.
- Use small batches and verify each move.
- Stop if authentication, folder mapping, or classification is uncertain.

## Planned architecture

- Python worker using Microsoft Graph delegated OAuth.
- GitHub Actions scheduler (target: every 10 minutes).
- OAuth tokens stored only as GitHub Actions secrets.
- Minimal, aggregate-only logs.

## Setup

Setup instructions will be added after validating the Microsoft account type and OAuth registration. Do not add credentials to this repository.

## Cost

Designed to run within free service allowances. Actual availability and limits depend on the GitHub account and Microsoft account configuration.
