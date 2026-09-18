import { HeroBanner } from "@/components/homepage/hero-banner";
import { BrandIntroduction } from "@/components/homepage/brand-introduction";
import { LifestyleCollections } from "@/components/homepage/lifestyle-collections";
import { FeaturedCollection } from "@/components/homepage/featured-collection";
import { CentralEdit } from "@/components/homepage/central-edit";
import { NewArrivals } from "@/components/homepage/new-arrivals";
import { LifestyleEditorial } from "@/components/homepage/lifestyle-editorial";
import { BestSellers } from "@/components/homepage/best-sellers";
import { SecondaryCampaign } from "@/components/homepage/secondary-campaign";
import { PromotionalBanner } from "@/components/homepage/promotional-banner";
import { BrandPhilosophy } from "@/components/homepage/brand-philosophy";
import { Newsletter } from "@/components/homepage/newsletter";
import {
  homepageHomeEverydaySlugs,
  homepageWorkTravelSlugs,
  homepageOutdoorWeekendSlugs,
} from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";

export default function HomePage() {
  const homeEveryday = getProductsBySlugs(homepageHomeEverydaySlugs);
  const workTravel = getProductsBySlugs(homepageWorkTravelSlugs);
  const outdoorWeekend = getProductsBySlugs(homepageOutdoorWeekendSlugs);

  return (
    <>
      <HeroBanner />
      <BrandIntroduction />
      <LifestyleCollections />
      <FeaturedCollection />
      <CentralEdit />
      <NewArrivals />
      <LifestyleEditorial
        eyebrow="Home + Everyday"
        title="The house, kept well."
        description="Accessories, kitchen, dining, lighting, and the quiet organizers that make a room feel finished."
        image="/banners/home-everyday.jpg"
        imageAlt="A contemporary bathroom with warm daylight and considered materials"
        ctaText="Shop Home"
        ctaLink="/categories/home"
        products={homeEveryday}
      />
      <LifestyleEditorial
        eyebrow="Work + Travel"
        title="A desk that works. A bag that travels."
        description="Workspace tools, carry pieces, and portable essentials for people who move between rooms and cities."
        image="/banners/work-travel.jpg"
        imageAlt="A warm contemporary desk with a laptop, lamp, and phone"
        ctaText="Shop Work"
        ctaLink="/categories/work"
        products={workTravel}
        reverse
      />
      <LifestyleEditorial
        eyebrow="Outdoor + Weekend"
        title="Just outside the door."
        description="Patio living, day trips, and weekend carry — polished, not camping-catalog."
        image="/banners/outdoor-weekend.jpg"
        imageAlt="A contemporary house exterior at dusk"
        ctaText="Shop Outdoor"
        ctaLink="/categories/outdoor"
        products={outdoorWeekend}
      />
      <BestSellers />
      <SecondaryCampaign />
      <PromotionalBanner />
      <BrandPhilosophy />
      <Newsletter />
    </>
  );
}
