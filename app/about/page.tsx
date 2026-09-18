import { company } from "@/data/company";
import { testimonials } from "@/data/testimonials";
import { PageHero, PageSection } from "@/components/ui/page-layout";
import { Container } from "@/components/ui/container";
import { StarRating } from "@/components/ui/star-rating";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import Image from "next/image";

export const metadata = { title: "About Us" };

export default function AboutPage() {
  return (
    <>
      <PageHero
        title={`About ${company.name}`}
        description={company.description}
        breadcrumbs={[{ label: "About Us" }]}
      />

      <Container className="pb-16">
        <div className="grid items-center gap-10 py-12 md:grid-cols-2 lg:gap-16">
          <div className="relative aspect-[4/3] overflow-hidden border border-border">
            <Image src="/banners/about.jpg" alt={`About ${company.name}`} fill className="object-cover" sizes="50vw" />
          </div>
          <PageSection title="Our Story">
            <p>
              R Central Holdings LLC began with a simple idea: a shop that feels like a well-edited home,
              not a warehouse. We gather products that are useful, attractive, and built for modern everyday
              life — the kind of objects that stay in rotation rather than in a drawer.
            </p>
            <p className="mt-4">
              Based at 691 Norristown Rd in Warminster, Pennsylvania, we ship a contemporary assortment for
              households, professionals, travelers, and gift buyers. The word “Holdings” is our company name,
              not a financial pitch. What we hold is a point of view: practical design, honest materials, and
              a calmer way to shop.
            </p>
          </PageSection>
        </div>

        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
          {[
            { title: "Thoughtful selection", desc: "Every piece is chosen for use, materials, and how it lives in a contemporary home." },
            { title: "Everyday quality", desc: "We favor things that hold up to real rooms, real kitchens, and real weeks." },
            { title: "Modern living", desc: "A Mid-Atlantic sensibility — warm, practical, and quietly refined." },
            { title: "Straightforward service", desc: "30-day returns, clear shipping, and a person on the other end of the email." },
          ].map(({ title, desc }) => (
            <div key={title} className="border border-border bg-card p-6">
              <h3 className="font-serif text-xl text-primary">{title}</h3>
              <p className="mt-2 text-sm text-muted-foreground">{desc}</p>
            </div>
          ))}
        </div>

        <PageSection title="What customers say" className="mt-16">
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5">
            {testimonials.map((t) => (
              <div key={t.id} className="border border-border bg-card p-6">
                <StarRating rating={t.rating} showCount={false} size="md" />
                <p className="mt-4 text-sm leading-relaxed text-muted-foreground">&ldquo;{t.text}&rdquo;</p>
                <p className="mt-4 text-sm font-medium">{t.name}</p>
                <p className="text-xs text-muted-foreground">{t.location}</p>
              </div>
            ))}
          </div>
        </PageSection>

        <div className="mt-12 text-center">
          <Button asChild size="lg">
            <Link href="/shop">Shop the collection</Link>
          </Button>
        </div>
      </Container>
    </>
  );
}
