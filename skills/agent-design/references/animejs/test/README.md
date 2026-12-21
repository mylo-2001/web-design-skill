# Running the test

In an empty folder `<lab>`:

```
npm install --ignore-scripts animejs@5.1.0
```

Then, from this folder, with Python and Playwright for Python installed:

```
python -X utf8 run.py <lab>/node_modules/animejs/dist/bundles/anime.esm.js
```

It opens headless Chromium and prints the number of checks and failures.
