"use client";

import Image from "next/image";
import Link from "next/link";
import { motion } from "framer-motion";
import { centralEdit, homepageCentralEditSlugs } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function CentralEdit() {
  const products = getProductsBySlugs(homepageCentralEditSlugs);

  return (
    <section className="py-16 md:py-24">
      <Container>
        <div className="grid items-stretch gap-0 overflow-hidden border border-border lg:grid-cols-12">
          <motion.div
            className="relative min-h-[360px] lg:col-span-5 lg:min-h-[640px]"
            initial={{ opacity: 0 }}
            whileInView={{ opacity: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
          >
            <Image
              src={centralEdit.image}
              alt="A contemporary suburban house at dusk with warm interior light"
              fill
              className="object-cover"
              sizes="(max-width: 1024px) 100vw, 42vw"
            />
          </motion.div>
          <div className="bg-ivory px-6 py-10 lg:col-span-7 lg:px-12 lg:py-14">
            <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-sage">{centralEdit.eyebrow}</p>
            <h2 className="mt-3 font-serif text-3xl text-primary md:text-5xl">{centralEdit.title}</h2>
            <p className="mt-4 max-w-xl text-muted-foreground">{centralEdit.description}</p>
            <div className="mt-8 grid grid-cols-2 gap-4 sm:grid-cols-2 lg:grid-cols-4">
              {products.map((product) => (
                <ProductCard key={product.id} product={product} compact />
              ))}
            </div>
            <Button asChild className="mt-8">
              <Link href={centralEdit.ctaLink}>{centralEdit.ctaText}</Link>
            </Button>
          </div>
        </div>
      </Container>
    </section>
  );
}
