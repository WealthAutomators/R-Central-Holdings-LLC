"use client";

import { useEffect, useState } from "react";
import { usePathname } from "next/navigation";
import { Navbar } from "@/components/navbar/navbar";
import { utilityBarMessage } from "@/data/homepage";
import { CartDrawer } from "@/components/cart/cart-drawer";
import { useCart } from "@/context/CartContext";
import { cn } from "@/lib/utils";

export function SiteHeader() {
  const [scrolled, setScrolled] = useState(false);
  const pathname = usePathname();
  const { closeCart } = useCart();

  useEffect(() => {
    closeCart();
  }, [pathname, closeCart]);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <div className={cn("sticky top-0 z-50 transition-shadow duration-300", scrolled ? "shadow-[0_1px_0_0_var(--border)]" : "")}>
      <div
        className={cn(
          "overflow-hidden border-b border-primary/20 bg-primary text-primary-foreground transition-all duration-300",
          scrolled ? "max-h-0 border-b-0 py-0" : "max-h-12"
        )}
      >
        <p className="px-4 py-2 text-center text-[11px] font-medium uppercase tracking-[0.22em]">
          {utilityBarMessage}
        </p>
      </div>
      <Navbar compact={scrolled} />
      <CartDrawer />
    </div>
  );
}
