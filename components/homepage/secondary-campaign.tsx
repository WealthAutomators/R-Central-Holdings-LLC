"use client";

import Image from "next/image";
import Link from "next/link";
import { motion } from "framer-motion";
import { secondaryCampaign, homepageFeaturedSlugs } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { Button } from "@/components/ui/button";
import { formatPrice } from "@/lib/format";

export function SecondaryCampaign() {
  const overlapping = getProductsBySlugs(homepageFeaturedSlugs).slice(0, 3);

  return (
    <section className="py-16 md:py-24">
      <div className="relative min-h-[70vh] overflow-hidden">
        <Image
          src={secondaryCampaign.image}
          alt="An open contemporary living space with wood, stone, and daylight"
          fill
          className="object-cover"
          sizes="100vw"
        />
        <div className="absolute inset-0 bg-gradient-to-r from-foreground/70 via-foreground/30 to-transparent" />
        <Container className="relative flex min-h-[70vh] items-center py-16">
          <motion.div
            className="max-w-lg text-white"
            initial={{ opacity: 0, y: 18 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6 }}
          >
            <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-white/70">
              {secondaryCampaign.eyebrow}
            </p>
            <h2 className="mt-4 font-serif text-4xl leading-tight md:text-5xl">{secondaryCampaign.title}</h2>
            <p className="mt-4 text-white/80">{secondaryCampaign.description}</p>
            <Button asChild size="lg" className="mt-8 bg-white text-primary hover:bg-ivory">
              <Link href={secondaryCampaign.ctaLink}>{secondaryCampaign.ctaText}</Link>
            </Button>
          </motion.div>
        </Container>
        <div className="pointer-events-none absolute inset-x-0 bottom-8 hidden justify-end px-10 lg:flex">
          <div className="pointer-events-auto grid max-w-xl grid-cols-3 gap-3">
            {overlapping.map((product) => (
              <Link
                key={product.id}
                href={`/product/${product.slug}`}
                className="border border-white/20 bg-ivory/95 p-3 shadow-lg backdrop-blur-sm"
              >
                <div className="relative aspect-square overflow-hidden">
                  <Image src={product.images[0]} alt={product.name} fill className="object-cover" sizes="140px" />
                </div>
                <p className="mt-2 line-clamp-2 text-xs font-medium text-foreground">{product.name}</p>
                <p className="mt-1 text-xs text-muted-foreground">{formatPrice(product.salePrice ?? product.price)}</p>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
