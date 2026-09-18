"use client";

import Link from "next/link";
import { homepageFeaturedSlugs } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function FeaturedCollection() {
  const products = getProductsBySlugs(homepageFeaturedSlugs);
  const lead = products[0];
  const rest = products.slice(1);

  if (!lead) return null;

  return (
    <section className="bg-card py-16 md:py-24">
      <Container>
        <div className="mb-10 max-w-xl">
          <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-sage">Featured</p>
          <h2 className="mt-2 font-serif text-3xl text-primary md:text-4xl">Pieces we would keep</h2>
          <p className="mt-3 text-muted-foreground">A short list — not a wall of sameness — for rooms that already have a point of view.</p>
        </div>
        <div className="grid gap-6 lg:grid-cols-12">
          <div className="lg:col-span-6">
            <ProductCard product={lead} featured />
          </div>
          <div className="grid grid-cols-2 gap-4 lg:col-span-6">
            {rest.slice(0, 4).map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        </div>
        <div className="mt-10 text-center">
          <Button asChild variant="outline">
            <Link href="/shop">Shop all products</Link>
          </Button>
        </div>
      </Container>
    </section>
  );
}
