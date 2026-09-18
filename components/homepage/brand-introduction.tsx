"use client";

import { motion } from "framer-motion";
import { brandIntroduction } from "@/data/homepage";
import { Container } from "@/components/ui/container";

export function BrandIntroduction() {
  return (
    <section className="bg-ivory py-20 md:py-28">
      <Container>
        <motion.div
          className="mx-auto max-w-3xl text-center"
          initial={{ opacity: 0, y: 16 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
        >
          <p className="text-[11px] font-semibold uppercase tracking-[0.28em] text-sage">{brandIntroduction.eyebrow}</p>
          <h2 className="mt-4 font-serif text-3xl leading-tight text-primary md:text-5xl">{brandIntroduction.title}</h2>
          <p className="mt-6 text-base leading-relaxed text-muted-foreground md:text-lg">{brandIntroduction.description}</p>
        </motion.div>
      </Container>
    </section>
  );
}
