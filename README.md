# Interactive Resume Project

This repository contains the source code for Dan Hoffmann's interactive web-based resume, optimized for both desktop/mobile screens and high-quality PDF printing.

## 🔗 Live Site
Your resume is hosted live on the web at:
👉 **[https://hoffmann19.github.io/resume/](https://hoffmann19.github.io/resume/)**

---

## 📂 Repository Contents
* **`index.html`** / **`resume.html`**: The primary resume file in the **Minimalist Editorial** layout.
  * Defaults to a premium **Midnight Navy & Amber Gold** dark theme.
  * Contains a **Light/Dark Mode** switcher.
  * Contains a **Skim View / Deep Dive** toggle that collapses tactical bullets to show an executive-level summary.
  * Masked email and phone number to protect against scraper bots.
* **`original_resume.html`**: The original two-column layout with the indigo/teal color palette.
* **`resume_terminal.html`**: A fun alternative layout featuring a retro command-line console where recruiters can type active commands (like `help`, `experience`, `skills`) to interact with your resume.
* **`.gitignore`**: Excludes system files (like `.DS_Store`) from Git tracking.

---

## 🛠 How to Make Updates

### 1. Locally Editing Content
1. Open the project folder `/Users/hoffmann19/resume` in your editor (e.g., VS Code).
2. Edit **`resume.md`** directly. You can update your contact info in the front matter block at the top, or update bullet points, roles, and skills using standard markdown formatting in the body.
   - For bullets that you only want to display in the **Deep Dive** view, prefix them with `[deep] ` (e.g. `- [deep] Champion the adoption...`).
3. Save the file.

### 2. Building and Pushing Updates Live
You have two ways to compile your changes into the HTML files:

* **Automatic Commit Hook (Recommended)**:
  You don't need to manually build! When you run a Git commit, the pre-commit hook automatically runs `build.py` to compile `resume.md` into `resume.html` and `index.html`, stages the compiled files, and commits everything together.
  ```bash
  git add resume.md
  git commit -m "Update experience details"
  git push
  ```

* **Manually Running the Build Script**:
  If you want to compile and preview your HTML files locally without making a Git commit, run:
  ```bash
  python3 build.py
  ```
  Then open `resume.html` in your browser (or refresh) to preview.

### 3. Printing/Saving as PDF
1. Open the website or local `resume.html` in your browser.
2. Select your desired view (e.g., click **Skim View** if you want a one-page printout, or keep **Deep Dive** for a full-length printout).
3. Click the **"Print or Save PDF"** button (or press `Cmd + P`).
4. Choose **Save as PDF** in your browser's print destination. 
*Note: The print styles automatically format the page to a clean black-and-white print layout, hiding the web buttons and tags.*

---

*This project was created and polished in collaboration with Antigravity (AI Pair Programmer).*
