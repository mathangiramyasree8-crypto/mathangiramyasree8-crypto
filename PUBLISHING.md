# Publishing guide

## Folder structure

```
profile-repo/                 <- upload the CONTENTS of this folder
├── README.md
├── .github/workflows/snake.yml
├── scripts/
│   ├── build_assets.py       (editable source of the artwork)
│   └── generate_stats.py     (stats, languages, streak cards)
└── assets/
    ├── hero.svg / hero-static.svg
    ├── monogram-animated.svg / monogram-static.svg / monogram-static.png
    └── divider.svg
guides/                       <- for you; do not upload
suggested-fixes/              <- optional code for the cafe repo; do not upload here
```

## 1. Upload to the profile repository

`mathangiramyasree8-crypto/mathangiramyasree8-crypto` already exists with GitHub's default README, which you will replace.

**With Git (most reliable):**

```bash
git clone https://github.com/mathangiramyasree8-crypto/mathangiramyasree8-crypto.git
# copy everything inside profile-repo/ into the cloned folder, including .github
cd mathangiramyasree8-crypto
git add .
git commit -m "Build animated developer profile"
git push
```

**In the browser:** use *Add file > Upload files* for `README.md`, `assets/` and `scripts/`. The `.github` folder is hidden on many computers, so use *Add file > Create new file*, type `.github/workflows/snake.yml` as the name, and paste the contents.

## 2. Enable Actions and permissions

1. Repository *Settings > Actions > General*.
2. Under *Actions permissions*, allow all actions (or allow `Platane/snk` and `crazy-max/ghaction-github-pages`).
3. Under *Workflow permissions*, choose **Read and write permissions** and save.

No personal token or secret is needed.

## 3. Run the workflow

1. Open the *Actions* tab.
2. Select **Update profile graphics** > *Run workflow*.
3. Wait for the green tick.
4. Switch to the `output` branch. You should see `snake-dark.svg`, `snake-light.svg`, `stats.svg`, `languages.svg` and `streak.svg`.
5. Reload your profile. The activity images are broken until this first run succeeds.

It then runs daily at about 06:00 IST (GitHub may start it late). GitHub pauses schedules after 60 days without repository activity; re-enable it in the Actions tab if so.

**If it fails:** open the red run and read the failing step. A `403` while publishing means step 2.3 was not saved.

## 4. Pin repositories

On your profile, choose *Customize your pins*. Pin only work you can explain line by line, in this order:

1. The Euphoria source repository (or `Event_Planning_Platform` once it has code and screenshots)
2. Your best Python application (the Flask cafe, if you publish it)
3. `Ramya_cafe_management_system`, after the fixes
4. `Algonex_Internship_Training`, after the fixes

Add your final-year projects near the top once their code is public. Leave the two duplicate Algonex repositories unpinned.

For each pinned repository, click the gear beside *About* and add a description and topics such as `python`, `nextjs` or `cli`.

## 5. Verification checklist

- [ ] Banner shows and the typing text cycles through four lines
- [ ] MRS monogram moves and the dot circles it
- [ ] Section dividers animate
- [ ] All six skill badges and both buttons load
- [ ] Workflow run is green and the `output` branch has five SVGs
- [ ] Stats, languages, streak and snake show on the profile
- [ ] Snake colours change between light and dark themes
- [ ] Live demo, repository, LinkedIn and email links open the right place
- [ ] Desktop: nothing overlaps
- [ ] Phone (browser, not only the GitHub app): cards stack and the name is readable
- [ ] With "reduce motion" on, the banner is still (depends on the browser)
- [ ] No phone number appears anywhere

**Optional:** set `assets/monogram-static.png` as your profile picture, though a clear photo usually works better with recruiters. Add your profile link to your resume and LinkedIn.
