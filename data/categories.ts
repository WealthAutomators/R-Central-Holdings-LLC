import { Category } from "@/types";
import { products } from "./products";

function count(slug: string) {
  return products.filter((p) => p.categorySlug === slug).length;
}

export const categories: Category[] = [
  {
    id: "1",
    slug: "home",
    name: "Home",
    image: "/categories/home.jpg",
    description: "Throws, lighting, bedding, and objects for a considered living room.",
    productCount: count("home"),
  },
  {
    id: "2",
    slug: "kitchen",
    name: "Kitchen",
    image: "/categories/kitchen.jpg",
    description: "Cookware, tableware, and tools for everyday meals and hosting.",
    productCount: count("kitchen"),
  },
  {
    id: "3",
    slug: "everyday",
    name: "Everyday",
    image: "/categories/everyday-lifestyle.jpg",
    description: "Apparel and accessories for the week as it actually unfolds.",
    productCount: count("everyday"),
  },
  {
    id: "4",
    slug: "work",
    name: "Work",
    image: "/categories/work.jpg",
    description: "Desk tools, bags, and lighting for a calmer workspace.",
    productCount: count("work"),
  },
  {
    id: "5",
    slug: "travel",
    name: "Travel",
    image: "/categories/travel-weekender.jpg",
    description: "Carry pieces and small tools for days away from home.",
    productCount: count("travel"),
  },
  {
    id: "6",
    slug: "outdoor",
    name: "Outdoor",
    image: "/categories/outdoor.jpg",
    description: "Patio, garden, and weekend pieces for life just outside the door.",
    productCount: count("outdoor"),
  },
  {
    id: "7",
    slug: "personal",
    name: "Personal",
    image: "/categories/personal-wellness.jpg",
    description: "Grooming, wellness, and small luxuries for the daily routine.",
    productCount: count("personal"),
  },
  {
    id: "8",
    slug: "gifts",
    name: "Gifts",
    image: "/categories/gifts.jpg",
    description: "Ready-to-give sets and objects worth wrapping.",
    productCount: count("gifts"),
  },
];

export function getCategoryBySlug(slug: string): Category | undefined {
  return categories.find((c) => c.slug === slug);
}
