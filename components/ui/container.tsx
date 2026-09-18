import { cn } from "@/lib/utils";
import { MAX_WIDTH } from "@/lib/constants";

interface ContainerProps {
  children: React.ReactNode;
  className?: string;
}

export function Container({ children, className }: ContainerProps) {
  return (
    <div className={cn("mx-auto w-full px-5 sm:px-8 lg:px-10", className)} style={{ maxWidth: MAX_WIDTH }}>
      {children}
    </div>
  );
}
