# QuickCompare (Blinkit vs Zepto vs Instamart) ⚡

Quick commerce grocery price comparison app that finds the lowest price and fastest delivery across Instamart, Blinkit, and Zepto!

## 📁 Project Structure

- **`/app`**: Mobile App Frontend (HTML/JS/Tailwind) ready for Android APK compilation.
- **`/backend`**: Express.js + `api-anything` caching server (deployable on Render.com for $0).
- **`/.github/workflows/build-apk.yml`**: GitHub Actions workflow that automatically builds the Android `.apk` on every push!

## 🚀 How to Build APK on GitHub (Free)

1. Create a new GitHub repository (e.g., `quickcompare-app`).
2. Push this folder to your repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit for QuickCompare APK"
   git remote add origin https://github.com/YOUR_USERNAME/quickcompare-app.git
   git push -u origin main
   ```
3. Go to the **Actions** tab on your GitHub repository.
4. You will see the **"Build Android APK"** action running.
5. In ~2-3 minutes, click on the completed run and download **`QuickCompare-Debug-APK`**!
