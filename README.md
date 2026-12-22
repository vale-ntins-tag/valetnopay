# ValetNoPay

ValetNoPay is a browser-based parking map beta. It helps you look for places tagged as free and see whether the recorded stay limit fits your visit. It started in Münster and now includes OpenStreetMap data from all 16 German federal states.

[Try the live beta](https://vale-ntins-tag.github.io/valetnopay/).

## Try it in a minute

Open **Tools** to see what the map labels mean, then return to **Map** and use **Set your stay (from / until)**. Look at how the map separates a recorded time limit from an unknown one.

## What the map can tell you

- The stay filter checks duration against recorded limits. An unknown limit does not mean unlimited parking.
- OpenStreetMap is volunteer-maintained. Coverage varies, and some candidates have not been checked against local signs.
- This is not a live vacancy map or a guarantee that you can park. Always check posted signs and temporary restrictions.

I defined the product concept and requirements. The implementation was AI-assisted.

## Repository layout

- `index.html`, `sw.js` (repository root): the deployed website, served by
  GitHub Pages from the main branch. These are build outputs - do not edit
  them directly.
- `app/`: the editable React + Vite source, the bundle builder and the test
  scripts.

## Make a change and publish it

Requires Node.js 20+, npm and Python 3.

```sh
cd app
npm ci
npm run build          # produces app/dist/
python3 bundle.py      # produces app/publish/index.html and app/publish/sw.js
```

Publish:

```sh
cp publish/index.html ../index.html
cp publish/sw.js ../sw.js
git add -A && git commit -m 'Describe the change'
git push
```

GitHub Pages deploys the root files automatically; the site updates about a
minute after the push.

## Undo a bad release

Every published state is a commit on the main branch. To roll back:

```sh
git log --oneline          # find the last good commit
git revert <bad-commit>    # or: git checkout <good-commit> -- index.html sw.js
git push
```
