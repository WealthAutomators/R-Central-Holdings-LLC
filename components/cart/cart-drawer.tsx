"use client";

import Image from "next/image";
import Link from "next/link";
import { X } from "lucide-react";
import { useCart } from "@/context/CartContext";
import { formatPrice } from "@/lib/format";
import { getEffectivePrice } from "@/data/products";
import { Button } from "@/components/ui/button";
import { QuantitySelector } from "@/components/ui/quantity-selector";
import { FREE_SHIPPING_THRESHOLD } from "@/lib/constants";

export function CartDrawer() {
  const { items, itemCount, subtotal, removeFromCart, updateQuantity, isCartOpen, closeCart } = useCart();
  const remaining = Math.max(0, FREE_SHIPPING_THRESHOLD - subtotal);

  if (!isCartOpen) return null;

  return (
    <div className="fixed inset-0 z-[70]" role="dialog" aria-modal="true" aria-label="Shopping cart">
      <button className="absolute inset-0 bg-foreground/40" aria-label="Close cart" onClick={closeCart} />
      <aside className="absolute inset-y-0 right-0 flex w-full max-w-md flex-col border-l border-border bg-ivory shadow-2xl">
        <div className="flex items-center justify-between border-b border-border px-5 py-4">
          <div>
            <h2 className="font-serif text-2xl text-primary">Bag</h2>
            <p className="text-xs uppercase tracking-[0.16em] text-muted-foreground">
              {itemCount} {itemCount === 1 ? "item" : "items"}
            </p>
          </div>
          <Button variant="ghost" size="icon" onClick={closeCart} aria-label="Close cart">
            <X className="h-5 w-5" />
          </Button>
        </div>

        <div className="flex-1 overflow-y-auto px-5 py-4">
          {items.length === 0 ? (
            <div className="py-16 text-center">
              <p className="text-muted-foreground">Your bag is empty.</p>
              <Button asChild className="mt-6" onClick={closeCart}>
                <Link href="/shop">Continue shopping</Link>
              </Button>
            </div>
          ) : (
            <ul className="space-y-5">
              {items.map((item) => (
                <li key={item.product.id} className="flex gap-4">
                  <Link href={`/product/${item.product.slug}`} onClick={closeCart} className="relative h-24 w-20 shrink-0 overflow-hidden border border-border">
                    <Image src={item.product.images[0]} alt={item.product.name} fill className="object-cover" sizes="80px" />
                  </Link>
                  <div className="min-w-0 flex-1">
                    <div className="flex justify-between gap-3">
                      <Link href={`/product/${item.product.slug}`} onClick={closeCart} className="text-sm font-medium leading-snug hover:text-primary">
                        {item.product.name}
                      </Link>
                      <button
                        className="text-xs uppercase tracking-wider text-muted-foreground hover:text-foreground"
                        onClick={() => removeFromCart(item.product.id)}
                      >
                        Remove
                      </button>
                    </div>
                    <p className="mt-1 text-sm">{formatPrice(getEffectivePrice(item.product))}</p>
                    <div className="mt-3">
                      <QuantitySelector
                        quantity={item.quantity}
                        onChange={(q) => updateQuantity(item.product.id, q)}
                      />
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>

        {items.length > 0 && (
          <div className="border-t border-border px-5 py-5">
            <p className="mb-3 text-xs text-muted-foreground">
              {remaining > 0
                ? `${formatPrice(remaining)} away from complimentary shipping.`
                : "Complimentary shipping applied."}
            </p>
            <div className="mb-4 flex items-center justify-between text-sm">
              <span>Subtotal</span>
              <span className="font-semibold">{formatPrice(subtotal)}</span>
            </div>
            <Button asChild className="w-full" size="lg" onClick={closeCart}>
              <Link href="/checkout">Checkout</Link>
            </Button>
            <Button asChild variant="secondary" className="mt-2 w-full" onClick={closeCart}>
              <Link href="/cart">View bag</Link>
            </Button>
          </div>
        )}
      </aside>
    </div>
  );
}
