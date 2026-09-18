import Link from "next/link";
import { promotionalBanner } from "@/data/homepage";
import { Button } from "@/components/ui/button";

export function PromotionalBanner() {
  return (
    <section className="bg-primary py-14 text-primary-foreground md:py-16">
      <div className="mx-auto flex max-w-5xl flex-col items-start justify-between gap-6 px-5 sm:px-8 md:flex-row md:items-center">
        <div>
          <h2 className="font-serif text-3xl md:text-4xl">{promotionalBanner.title}</h2>
          <p className="mt-3 max-w-xl text-white/75">{promotionalBanner.description}</p>
        </div>
        <Button asChild size="lg" className="bg-white text-primary hover:bg-ivory">
          <Link href={promotionalBanner.buttonLink}>{promotionalBanner.buttonText}</Link>
        </Button>
      </div>
    </section>
  );
}
