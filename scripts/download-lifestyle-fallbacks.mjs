/**
 * Retry-only lifestyle photography download with fallback Unsplash IDs.
 */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC = path.join(__dirname, "..", "public");

const TARGETS = [
  { file: "banners/about.jpg", photos: ["photo-1556912173-46c336c7fd55", "photo-1556909172-54557c7e4fb7", "photo-1600489000022-c2086d79f9d4"] },
  { file: "banners/home-everyday.jpg", photos: ["photo-1615873964743-90a0b759fc5e", "photo-1600566752355-35792bedcfea", "photo-1631679705879-a6ba6902b779"] },
  { file: "categories/travel.jpg", photos: ["photo-1469854523086-cc02fe5d8800", "photo-1476514525535-07fb3b4ae5f1", "photo-1436491865332-7a61a109cc05"] },
];

function unsplashUrl(photoId, width = 1600) {
  return `https://images.unsplash.com/${photoId}?fm=jpg&q=85&w=${width}&auto=format&fit=crop`;
}

async function download(url) {
  const res = await fetch(url, {
    headers: { "User-Agent": "RCentralHoldings/1.0 (lifestyle-images)" },
    redirect: "follow",
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  if (buf.length < 8000) throw new Error("File too small");
  return buf;
}

async function main() {
  for (const target of TARGETS) {
    const dest = path.join(PUBLIC, target.file);
    if (fs.existsSync(dest) && fs.statSync(dest).size > 8000) {
      console.log(`skip ${target.file}`);
      continue;
    }
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    let saved = false;
    for (const photo of target.photos) {
      try {
        const buf = await download(unsplashUrl(photo));
        fs.writeFileSync(dest, buf);
        console.log(`✓ ${target.file} ← ${photo}`);
        saved = true;
        break;
      } catch (err) {
        console.warn(`  ${photo}: ${err.message}`);
      }
    }
    if (!saved) {
      console.error(`✗ ${target.file}`);
      process.exitCode = 1;
    }
  }
}

main();
