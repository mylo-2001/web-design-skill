# Running the test

In an empty folder `<lab>`:

```
npm install --ignore-scripts @theatre/core@0.7.2 ogl@1.0.11 esbuild
```

Then, from this folder, with Python and Playwright for Python installed:

```
python -X utf8 run.py <lab>/node_modules
```

It opens headless Chromium and prints the number of checks and failures.
