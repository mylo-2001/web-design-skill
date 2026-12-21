# Running the test

In an empty folder `<lab>`:

```
npm install --ignore-scripts @rive-app/canvas@2.61.0 esbuild
```

Also put two sample files from the MIT repo rive-app/rive-wasm in `<lab>/assets/`:
`js/examples/_frameworks/parcel_example_canvas/rating_animation.riv` and `js/test/assets/data_bind_runtime_test.riv`.

Then, from this folder, with Python and Playwright for Python installed:

```
python -X utf8 run.py <lab>
```

It opens headless Chromium and prints the number of checks and failures.
