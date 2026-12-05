# Smart Study & Quiz

A mobile-friendly, installable study and quiz app. It runs as a static website and does not need a server, account, API key, or build step.

## Features

- Multiple-choice quizzes with instant feedback and explanations
- Add and delete questions with four answer choices
- Flashcards with tap-to-flip answers
- Personal study notes
- Accuracy and recent activity tracking
- 25-minute focus timer
- Download and restore a JSON backup
- Installable Progressive Web App (PWA) with offline app-shell caching
- Responsive layout for phones, tablets and desktops
- Automated smoke tests and GitHub Pages deployment workflow

## Run locally

Open `index.html` in a modern browser. For service-worker/offline and install support, serve the folder over localhost or HTTPS rather than opening the file directly.

## Publish with GitHub Pages

The repository includes `.github/workflows/deploy.yml`. First, open **Settings → Pages** in this repository and set **Build and deployment → Source** to **GitHub Actions**. This one-time setting must be enabled by the repository owner. Then each push to `main` validates the app and deploys it with GitHub Actions. Check the **Actions** tab for the deployment result.

After a successful deployment, GitHub Actions prints the live site URL in the deployment job's environment.

## Data and privacy

Questions, notes, flashcards and progress are saved in the browser's local storage on the current device and browser. They are not uploaded to GitHub or synced between devices. Clearing browser data can erase them. Use **Add Questions → Backup and restore → Download backup** regularly, and use **Restore backup** on the same or another device to recover your data.

This is a static client-side app. It does not currently provide cloud accounts, multi-device sync, teacher dashboards, or a server-side database.

## Project files

- `index.html`: app interface and client-side logic
- `manifest.webmanifest`: install metadata
- `sw.js`: offline app-shell service worker
- `icon.svg`: app icon
- `tests/smoke_test.py`: basic automated checks
- `.github/workflows/deploy.yml`: validation and Pages deployment
