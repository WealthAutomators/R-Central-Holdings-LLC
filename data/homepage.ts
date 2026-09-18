import { Feature, HeroSlide, PromoBanner } from "@/types";

export const utilityBarMessage = "Complimentary shipping on orders over $75 · Thoughtfully packed in Warminster, PA";

export const heroSlides: HeroSlide[] = [
  {
    id: "1",
    image: "/hero/hero-1.jpg",
    headline: "Everyday, Better Considered",
    description:
      "Useful, well-made pieces for the rooms you live in, the work you do, and the weekends you keep.",
    ctaText: "Shop the Edit",
    ctaLink: "/shop",
    secondaryCtaText: "New Arrivals",
    secondaryCtaLink: "/new-arrivals",
  },
];

export const brandIntroduction = {
  eyebrow: "R Central Holdings LLC",
  title: "A curated destination for modern everyday life.",
  description:
    "We select objects that earn their place — practical, attractive, and built for real households. From Warminster, we ship a tightly edited assortment for home, kitchen, work, travel, and the hours in between.",
};

export const lifestyleCollections = [
  { slug: "home", name: "Home", image: "/categories/home.jpg", caption: "Rooms that feel finished." },
  { slug: "kitchen", name: "Kitchen", image: "/categories/kitchen.jpg", caption: "Tools for daily meals." },
  { slug: "everyday", name: "Everyday", image: "/categories/everyday-lifestyle.jpg", caption: "What you reach for first." },
  { slug: "work", name: "Work", image: "/categories/work.jpg", caption: "A calmer desk." },
  { slug: "travel", name: "Travel", image: "/categories/travel-weekender.jpg", caption: "Carry, then return." },
  { slug: "outdoor", name: "Outdoor", image: "/categories/outdoor.jpg", caption: "Yard, patio, weekend." },
  { slug: "personal", name: "Personal", image: "/categories/personal-wellness.jpg", caption: "The quiet routine." },
  { slug: "gifts", name: "Gifts", image: "/categories/gifts.jpg", caption: "Ready to wrap." },
];

export const features: Feature[] = [
  {
    id: "1",
    icon: "truck",
    title: "Free Shipping Over $75",
    description: "Standard delivery in 3–5 business days across the contiguous United States.",
  },
  {
    id: "2",
    icon: "shield",
    title: "Secure Checkout",
    description: "Your payment information is protected with industry-standard encryption.",
  },
  {
    id: "3",
    icon: "rotate",
    title: "30-Day Returns",
    description: "Unused items in original packaging can be returned within 30 days.",
  },
  {
    id: "4",
    icon: "headphones",
    title: "Real Support",
    description: "Write us Monday through Friday. We answer within one business day.",
  },
];

export const dealsEndTime = new Date(Date.now() + 1000 * 60 * 60 * 18).toISOString();

export const homepageFeaturedSlugs = [
  "dayroom-knit-throw",
  "copper-stovetop-kettle",
  "washed-linen-bedding",
  "canvas-weekender",
  "brass-table-lamp",
  "cast-iron-skillet",
] as const;

export const homepageCentralEditSlugs = [
  "round-entry-mirror",
  "everyday-ceramic-mug",
  "hardcover-notebook",
  "insulated-travel-tumbler",
] as const;

export const homepageNewArrivalSlugs = [
  "tripod-floor-lamp",
  "pour-over-coffee-set",
  "mustard-travel-backpack",
  "cotton-patio-hammock",
  "gold-bangle-set",
  "porcelain-tea-set",
] as const;

export const homepageHomeEverydaySlugs = [
  "washed-linen-bedding",
  "dayroom-knit-throw",
  "celadon-dinner-plates",
  "walnut-cutting-board",
  "woven-storage-basket",
  "reed-home-diffuser",
] as const;

export const homepageWorkTravelSlugs = [
  "standing-desk-lamp",
  "leather-messenger-bag",
  "canvas-weekender",
  "weekly-desk-planner",
  "linen-laptop-sleeve",
  "leather-crossbody",
] as const;

export const homepageOutdoorWeekendSlugs = [
  "weekend-picnic-blanket",
  "enamel-watering-can",
  "cotton-patio-hammock",
  "cedar-bird-feeder",
  "insulated-weekend-bottle",
  "garden-hand-tools",
] as const;

export const homepageBestsellerSlugs = [
  "cast-iron-skillet",
  "dayroom-knit-throw",
  "canvas-weekender",
  "central-gift-box",
  "yoga-mat",
  "leather-messenger-bag",
  "everyday-ceramic-mug",
  "insulated-travel-tumbler",
] as const;

export const homepageDealsSlugs = [
  "bath-towel-set",
  "washed-linen-bedding",
  "cast-iron-skillet",
  "everyday-court-sneakers",
  "central-gift-box",
] as const;

export const promotionalBanner: PromoBanner = {
  id: "1",
  title: "The house, put in order.",
  description:
    "A tighter edit of home, kitchen, and everyday pieces — selected to last, priced to use.",
  buttonText: "Shop New Arrivals",
  buttonLink: "/new-arrivals",
  image: "/banners/campaign.jpg",
};

export const aboutSection = {
  title: "Chosen slowly. Used daily.",
  description:
    "R Central Holdings LLC is not a department store and not a specialty shop. We gather a practical, attractive assortment for modern households — objects that hold up to real use and look at home in a contemporary American house.",
  checklist: [
    "Edited across home, kitchen, work, travel, and outdoor living",
    "Materials you can name: cotton, oak, leather, stoneware, brass",
    "Packed and shipped from Warminster, Pennsylvania",
    "Straightforward returns and a person on the other end of the email",
  ],
  buttonText: "Our Story",
  buttonLink: "/about",
  image: "/banners/about.jpg",
};

export const centralEdit = {
  eyebrow: "Signature",
  title: "The Central Edit",
  description:
    "The pieces at the center of a well-run house: a mirror by the door, a mug you actually like, a notebook that stays on the desk, a tumbler for the commute.",
  image: "/banners/central-edit.jpg",
  ctaText: "Shop the Edit",
  ctaLink: "/shop",
};

export const secondaryCampaign = {
  eyebrow: "Living, indoors and out",
  title: "Rooms with daylight. Weekends with a little air.",
  description:
    "Open plans, quiet materials, and products that belong in them — from the dining table to the patio.",
  image: "/banners/campaign.jpg",
  ctaText: "Explore Home",
  ctaLink: "/categories/home",
};

export const brandPhilosophy = {
  eyebrow: "How we choose",
  title: "Useful first. Attractive always.",
  statement:
    "We look for products that do a job well, feel good in the hand, and sit comfortably in a contemporary home. Quality is the material and the making — not a logo. Everyday usefulness is the point.",
};

export const featuredCollection = {
  title: "Featured Collection",
  description: "A short list of pieces we would put in our own rooms.",
  bannerImage: "/banners/featured.jpg",
  categorySlug: "home",
};

export const bestSellerTabs = [
  { label: "All", slug: "all" },
  { label: "Home", slug: "home" },
  { label: "Kitchen", slug: "kitchen" },
  { label: "Everyday", slug: "everyday" },
  { label: "Travel", slug: "travel" },
];

export const newsletter = {
  title: "Notes from the shop",
  description: "New arrivals, a short seasonal edit, and the occasional offer. No noise.",
  placeholder: "Your email address",
  buttonText: "Join",
};

export const sortOptions = [
  { value: "featured", label: "Featured" },
  { value: "newest", label: "Newest" },
  { value: "price-asc", label: "Price: Low to High" },
  { value: "price-desc", label: "Price: High to Low" },
  { value: "rating", label: "Top Rated" },
];
