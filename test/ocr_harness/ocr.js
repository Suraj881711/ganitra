const path = require("path");
const Tesseract = require("tesseract.js");
const lang = process.argv[2];
const image = process.argv[3];
(async function () {
  let worker;
  try {
    worker = await Tesseract.createWorker(lang, 1, {
      langPath: path.join(__dirname, "tessdata"),
      gzip: true
    });
    const result = await worker.recognize(image);
    process.stdout.write(JSON.stringify({
      ok: true, text: result.data.text || ""
    }) + "\n");
  } catch (error) {
    process.stdout.write(JSON.stringify({
      ok: false, error: String(error)
    }) + "\n");
    process.exitCode = 1;
  } finally {
    if (worker) await worker.terminate();
  }
})();
