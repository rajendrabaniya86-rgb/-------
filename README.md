# Smart Study & Quiz

A mobile-friendly, offline-first study and quiz app. No login, signup, account, server, API key, cloud database, or internet connection is required while using the downloaded app.

## Features

- Offline AI Answer Finder searches saved quiz questions, correct answers, explanations, flashcards and notes\n- Clearly reports when no matching saved answer is found; it does not invent answers\n- Multiple-choice quizzes with instant feedback and explanations
- Add and delete questions with four answer choices
- Flashcards with tap-to-flip answers
- Personal study notes
- Accuracy and recent activity tracking
- 25-minute focus timer
- Download and restore a JSON backup
- Optional PWA install and offline app-shell cache when first opened over HTTPS
- Responsive layout for phones, tablets and desktops
- Automated smoke tests and JavaScript syntax checks

## Offline use

The app itself uses only local HTML, CSS and JavaScript. It has no external scripts, stylesheets, libraries, APIs, or network requests in its main app code. The Offline AI Answer Finder searches the study content stored in this app on your device. It is a local search/retrieval feature, not a large generative AI model, so it can only answer from material you have added or that came with the app.

To use it without internet:
1. Download the repository as a ZIP while online and extract it on your device, or save the app files locally.
2. Open `index.html` in a modern browser.
3. Use Quiz, Flashcards, Notes, Add Questions and the focus timer without internet.

If you use the installable PWA route, open the app once over HTTPS while online so the service worker can cache the app shell. After that, the cached app can open offline. The service worker is not available when opening a local `file://` HTML file, but the study app itself still works from its local files.

## Data and privacy

Questions, notes, flashcards and progress are stored in the browser's local storage on the current device and browser. They are not sent to a server and do not sync between devices. Clearing browser data may erase them. Use **Add Questions → Backup and restore → Download backup** regularly, and use **Restore backup** to recover data from a JSON backup.

## Project files

- `index.html`: app interface, study features and offline answer search
- `manifest.webmanifest`: install metadata
- `sw.js`: optional offline app-shell cache for HTTPS/PWA use
- `icon.svg`: app icon
- `tests/test_smoke.py`: automated smoke tests
- `.github/workflows/deploy.yml`: repository code validation only; it does not deploy a website

GitHub Actions validation requires internet on GitHub's runner, but it is only a development check. It is not required to run the app offline.


The answer finder supports Unicode text matching, including Devanagari-script study content, using keywords present in the saved source.
