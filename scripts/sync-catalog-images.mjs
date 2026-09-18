/**
 * Copies semantically matched assets from the shared product library
 * into public/products/. The central library is treated as read-only.
 */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIBRARY = "/Users/solomon/Documents/Ecommerce-Product-Library";
const DEST = path.join(ROOT, "public", "products");

const MAP = [
  ["electric-kettle", ["kitchen-dining/tea-kettle-001.jpg"]],
  ["bath-towel-set", ["gifts-lifestyle/bath-towel-set-001.jpg"]],
  ["yoga-mat", ["fitness-wellness/yoga-mat-001.jpg", "fitness-wellness/yoga-mat-002.jpg"]],
  ["standing-desk-lamp", ["electronics/clip-desk-light-001.jpg"]],
  ["leather-wallet", ["accessories/leather-wallet-001.jpg", "accessories/leather-wallet-002.jpg"]],
  ["dayroom-knit-throw", ["home-living/knit-throw-blanket-001.jpg"]],
  ["ceramic-table-lamp", ["home-living/ceramic-table-lamp-001.jpg", "home-living/ceramic-table-lamp-002.jpg"]],
  ["linen-cushion-pair", ["home-living/linen-cushion-cover-001.jpg", "home-living/linen-cushion-cover-002.jpg"]],
  ["stoneware-floor-vase", ["home-living/ceramic-vase-001.jpg", "home-living/ceramic-vase-002.jpg"]],
  ["oak-floating-shelf", ["home-living/floating-wall-shelf-001.jpg"]],
  ["quiet-landscape-print", ["home-living/art-print-001.jpg"]],
  ["round-entry-mirror", ["home-living/round-wall-mirror-001.jpg"]],
  ["walnut-side-table", ["home-living/wooden-side-table-001.jpg"]],
  ["washed-linen-bedding", ["home-living/linen-bedding-set-001.jpg"]],
  ["woven-wool-rug", ["home-living/patterned-woven-rug-001.jpg"]],
  ["brass-taper-holders", ["home-living/brass-candle-holder-001.jpg"]],
  ["ceramic-planter", ["home-living/ceramic-plant-pot-001.jpg", "home-living/ceramic-plant-pot-002.jpg"]],
  ["reed-home-diffuser", ["home-living/reed-diffuser-001.jpg"]],
  ["woven-storage-basket", ["home-living/woven-storage-basket-001.jpg", "home-living/woven-storage-basket-002.jpg"]],
  ["stoneware-dinner-plates", ["kitchen-dining/stoneware-dinner-plate-001.jpg", "kitchen-dining/stoneware-dinner-plate-002.jpg"]],
  ["everyday-ceramic-mug", ["kitchen-dining/ceramic-mug-001.jpg", "kitchen-dining/ceramic-mug-002.jpg"]],
  ["walnut-cutting-board", ["kitchen-dining/wooden-cutting-board-001.jpg", "kitchen-dining/wooden-cutting-board-002.jpg"]],
  ["cast-iron-skillet", ["kitchen-dining/cast-iron-skillet-001.jpg"]],
  ["glass-storage-canisters", ["kitchen-dining/glass-storage-jar-001.jpg", "kitchen-dining/glass-storage-jar-002.jpg"]],
  ["pour-over-coffee-set", ["gifts-lifestyle/pour-over-coffee-set-001.jpg"]],
  ["matte-flatware-set", ["kitchen-dining/cutlery-set-001.jpg"]],
  ["stoneware-teapot", ["kitchen-dining/teapot-001.jpg"]],
  ["stemmed-wine-glasses", ["kitchen-dining/wine-glass-001.jpg"]],
  ["spice-jar-set", ["kitchen-dining/spice-jar-set-001.jpg"]],
  ["merino-wool-scarf", ["accessories/wool-scarf-001.jpg"]],
  ["compact-umbrella", ["accessories/umbrella-001.jpg"]],
  ["tanned-leather-belt", ["accessories/leather-belt-001.jpg"]],
  ["organic-cotton-tee", ["apparel/cotton-tshirt-001.jpg", "apparel/cotton-tshirt-002.jpg"]],
  ["merino-crew-sweater", ["apparel/knit-sweater-001.jpg", "apparel/knit-sweater-002.jpg"]],
  ["everyday-court-sneakers", ["apparel/sneakers-001.jpg", "apparel/sneakers-002.jpg"]],
  ["leather-key-tray", ["accessories/key-organizer-001.jpg"]],
  ["hardcover-notebook", ["office-desk/hardcover-notebook-001.jpg", "office-desk/hardcover-notebook-002.jpg"]],
  ["brass-fountain-pen", ["office-desk/fountain-pen-001.jpg"]],
  ["walnut-laptop-stand", ["office-desk/laptop-stand-001.jpg"]],
  ["weekly-desk-planner", ["office-desk/weekly-planner-001.jpg"]],
  ["leather-messenger-bag", ["travel-bags/messenger-bag-001.jpg"]],
  ["linen-laptop-sleeve", ["travel-bags/laptop-sleeve-001.jpg"]],
  ["canvas-weekender", ["travel-bags/weekender-duffel-bag-001.jpg"]],
  ["structured-carry-case", ["travel-bags/vintage-travel-suitcase-001.jpg", "travel-bags/vintage-travel-suitcase-002.jpg"]],
  ["leather-luggage-tag", ["travel-bags/luggage-tag-001.jpg"]],
  ["insulated-travel-tumbler", ["kitchen-dining/insulated-travel-tumbler-001.jpg"]],
  ["canvas-daypack", ["travel-bags/canvas-daypack-001.jpg"]],
  ["leather-crossbody", ["travel-bags/crossbody-bag-001.jpg", "travel-bags/crossbody-bag-002.jpg"]],
  ["instant-film-camera", ["electronics/instant-camera-001.jpg"]],
  ["patio-lantern", ["outdoor/camping-lantern-001.jpg", "outdoor/camping-lantern-002.jpg"]],
  ["weekend-picnic-blanket", ["outdoor/picnic-blanket-001.jpg", "outdoor/picnic-blanket-002.jpg"]],
  ["enamel-watering-can", ["outdoor/watering-can-001.jpg"]],
  ["backyard-hammock", ["outdoor/camping-hammock-001.jpg", "outdoor/camping-hammock-002.jpg"]],
  ["insulated-weekend-bottle", ["outdoor/insulated-outdoor-bottle-001.jpg"]],
  ["garden-hand-tools", ["outdoor/garden-tools-001.jpg"]],
  ["woven-picnic-basket", ["outdoor/picnic-basket-001.jpg"]],
  ["cedar-bird-feeder", ["outdoor/bird-feeder-001.jpg"]],
  ["scented-soy-candle", ["gifts-lifestyle/scented-candle-001.jpg", "gifts-lifestyle/scented-candle-002.jpg"]],
  ["cedar-grooming-kit", ["gifts-lifestyle/grooming-kit-001.jpg"]],
  ["analog-wristwatch", ["accessories/wristwatch-001.jpg", "accessories/wristwatch-002.jpg"]],
  ["ceramic-jewelry-dish", ["accessories/jewelry-dish-001.jpg"]],
  ["linen-soap-set", ["gifts-lifestyle/soap-bar-set-001.jpg"]],
  ["central-gift-box", ["gifts-lifestyle/gift-box-001.jpg", "gifts-lifestyle/gift-box-002.jpg"]],
  ["porcelain-tea-set", ["gifts-lifestyle/tea-gift-set-001.jpg"]],
  ["walnut-chess-set", ["gifts-lifestyle/chess-set-001.jpg"]],
  ["botanical-oil-set", ["gifts-lifestyle/essential-oil-set-001.jpg"]],
  ["linen-playing-cards", ["gifts-lifestyle/playing-cards-001.jpg"]],
  ["compact-e-reader", ["electronics/e-reader-001.jpg"]],
  ["gold-bangle-set", ["accessories/bracelet-001.jpg"]],
];

fs.mkdirSync(DEST, { recursive: true });

const usedSources = new Set();
let copied = 0;

for (const [slug, sources] of MAP) {
  sources.forEach((rel, index) => {
    const src = path.join(LIBRARY, "images", rel);
    if (!fs.existsSync(src)) {
      console.error(`MISSING library file: ${rel}`);
      process.exitCode = 1;
      return;
    }
    if (usedSources.has(rel)) {
      console.error(`Duplicate source selected: ${rel}`);
      process.exitCode = 1;
      return;
    }
    usedSources.add(rel);
    const destName = `${slug}-${index + 1}.jpg`;
    fs.copyFileSync(src, path.join(DEST, destName));
    copied++;
    console.log(`✓ ${destName} ← ${rel}`);
  });
}

console.log(`\nCopied ${copied} unique product images.`);
