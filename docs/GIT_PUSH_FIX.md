# Fix: "src refspec main does not match any" (Windows)

Steps to diagnose and fix:

1. Check current branch:
   git branch --show-current

2. If this prints nothing (no branch), or you don't have any commits:
   git checkout -b main
   rem create an initial commit if repository is empty
   echo > .gitkeep
   git add .gitkeep
   git commit -m "chore: initial commit"

3. If your current branch is not `main`, rename it:
   git branch -M main

4. Verify remote name (common typo: `orgin` -> `origin`):
   git remote -v

   If remote is missing or misnamed, add or correct it:
   git remote add origin https://github.com/USERNAME/REPO.git

5. Push to remote:
   git push -u origin main

Notes:
- The error "src refspec main does not match any" means Git can't find a local ref named `main` with commits to push.
- If you intended to push an existing branch (e.g., `master`), either push that branch (`git push -u origin master`) or rename it to `main`.
