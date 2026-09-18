"use client";

import Image from "next/image";
import Link from "next/link";
import { Product } from "@/types";
import { ProductCard } from "@/components/product/product-card";
import { Container } from "@/components/ui/container";
import { cn } from "@/lib/utils";

interface LifestyleEditorialProps {
  eyebrow: string;
  title: string;
  description: string;
  image: string;
  imageAlt: string;
  ctaText: string;
  ctaLink: string;
  products: Product[];
  reverse?: boolean;
}

export function LifestyleEditorial({
  eyebrow,
  title,
  description,
  image,
  imageAlt,
  ctaText,
  ctaLink,
  products,
  reverse = false,
}: LifestyleEditorialProps) {
  return (
    <section className="py-16 md:py-20">
      <Container>
        <div className={cn("grid items-center gap-8 lg:grid-cols-12 lg:gap-12", reverse && "")}>
          <div className={cn("lg:col-span-5", reverse && "lg:order-2")}>
            <div className="relative aspect-[4/5] overflow-hidden bg-muted md:aspect-[5/6]">
              <Image src={image} alt={imageAlt} fill className="object-cover" sizes="(max-width: 1024px) 100vw, 42vw" />
            </div>
          </div>
          <div className={cn("lg:col-span-7", reverse && "lg:order-1")}>
            <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-sage">{eyebrow}</p>
            <h2 className="mt-2 font-serif text-3xl text-primary md:text-4xl">{title}</h2>
            <p className="mt-3 max-w-lg text-muted-foreground">{description}</p>
            <Link href={ctaLink} className="mt-4 inline-block text-sm font-medium uppercase tracking-[0.16em] text-primary">
              {ctaText}
            </Link>
            <div className="mt-8 grid grid-cols-2 gap-4 sm:grid-cols-3">
              {products.slice(0, 6).map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          </div>
        </div>
      </Container>
    </section>
  );
}
