TZR GUILD — INDIA SOLO GLORY TRACKER

Settings: India server label, Solo player, 500+ Glory per match goal,
20,000 total Glory target. Enter each match result manually; the app
adds it to the running total and shows whether that match reached 500.

This is a manual tracker only. It does not connect to Free Fire, automate
matches, create accounts, manipulate game data, or farm Glory.

BUILD WITH TERMUX + GITHUB ACTIONS
1. Extract this ZIP on your phone.
2. In Termux run:
   pkg update -y
   pkg install git gh -y
3. Create an empty GitHub repository named tzr-guild-tracker.
4. In Termux, change directory to the extracted project folder.
5. Run:
   git init
   git add .
   git commit -m "TZR Guild tracker"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/tzr-guild-tracker.git
   git push -u origin main
   Replace YOUR-USERNAME with your GitHub username.
6. On GitHub, open the repository → Actions → Build Android APK → Run workflow.
7. When complete, open the workflow run and download the
   TZR-Guild-India-Glory-Tracker artifact. Extract it to get the APK.

Termux handles project upload; GitHub Actions builds the Android APK.
