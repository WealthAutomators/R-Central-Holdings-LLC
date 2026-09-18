"use client";

import { motion } from "framer-motion";
import { brandPhilosophy } from "@/data/homepage";
import { Container } from "@/components/ui/container";

export function BrandPhilosophy() {
  return (
    <section className="bg-ivory py-20 md:py-28">
      <Container>
        <motion.div
          className="mx-auto max-w-3xl text-center"
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
        >
          <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-sage">{brandPhilosophy.eyebrow}</p>
          <h2 className="mt-4 font-serif text-3xl text-primary md:text-5xl">{brandPhilosophy.title}</h2>
          <p className="mt-6 text-lg leading-relaxed text-muted-foreground">{brandPhilosophy.statement}</p>
        </motion.div>
      </Container>
    </section>
  );
}
