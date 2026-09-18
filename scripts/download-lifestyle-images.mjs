/**
 * Downloads contemporary American lifestyle photography for homepage,
 * category, and editorial campaign slots. Does not touch product images.
 */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC = path.join(__dirname, "..", "public");

const TARGETS = [
  { file: "hero/hero-1.jpg", photo: "photo-1600210492486-724fe5c67fb0", width: 2400 },
  { file: "banners/about.jpg", photo: "photo-1556912173-46c336c7fd55", width: 1600 },
  { file: "banners/featured.jpg", photo: "photo-1616486338812-3dadae4b4ace", width: 1600 },
  { file: "banners/central-edit.jpg", photo: "photo-1600585154340-be6161a56a0c", width: 1800 },
  { file: "banners/home-everyday.jpg", photo: "photo-1600566753190-17fedebaa088", width: 1600 },
  { file: "banners/work-travel.jpg", photo: "photo-1593062096033-9a26b09da705", width: 1600 },
  { file: "banners/outdoor-weekend.jpg", photo: "photo-1600585154526-990dced4db0d", width: 1600 },
  { file: "banners/campaign.jpg", photo: "photo-1600607687939-ce8a6c25118c", width: 2000 },
  { file: "categories/home.jpg", photo: "photo-1618221195710-dd6b41faaea6", width: 1200 },
  { file: "categories/kitchen.jpg", photo: "photo-1556909114-f6e7ad7d3136", width: 1200 },
  { file: "categories/everyday.jpg", photo: "photo-1441986300917-64674bd600d8", width: 1200 },
  { file: "categories/work.jpg", photo: "photo-1497215728101-856f4ea42174", width: 1200 },
  { file: "categories/travel.jpg", photo: "photo-1488646953014-85cb44e3bb0f", width: 1200 },
  { file: "categories/outdoor.jpg", photo: "photo-1416879595882-3373a0480b5b", width: 1200 },
  { file: "categories/personal.jpg", photo: "photo-1600566753086-00f18fb6b3ea", width: 1200 },
  { file: "categories/gifts.jpg", photo: "photo-1513885535751-8b9238bd345a", width: 1200 },
];

function unsplashUrl(photoId, width) {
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
  let success = 0;
  for (const target of TARGETS) {
    const dest = path.join(PUBLIC, target.file);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    try {
      const buf = await download(unsplashUrl(target.photo, target.width));
      fs.writeFileSync(dest, buf);
      success++;
      console.log(`✓ ${target.file} ← ${target.photo} (${buf.length} bytes)`);
    } catch (err) {
      console.error(`✗ ${target.file}: ${err.message}`);
      process.exitCode = 1;
    }
  }
  console.log(`\nDone: ${success}/${TARGETS.length}`);
}

main();
