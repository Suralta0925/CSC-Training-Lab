import { useEffect, useRef, useState } from 'react';

/** Counts down from `remainingS` (taken from the server). Calls `onExpire` once when it reaches zero. */
export function useCountdown(remainingS: number | null, onExpire?: () => void): number | null {
  const [left, setLeft] = useState<number | null>(remainingS);
  const endsAt = useRef<number | null>(null);
  const fired = useRef(false);
  const cb = useRef(onExpire);
  cb.current = onExpire;

  useEffect(() => {
    fired.current = false;
    if (remainingS === null) {
      setLeft(null);
      endsAt.current = null;
      return;
    }
    endsAt.current = Date.now() + remainingS * 1000;
    setLeft(remainingS);
    const tick = () => {
      const s = Math.max(0, Math.ceil(((endsAt.current ?? 0) - Date.now()) / 1000));
      setLeft(s);
      if (s === 0 && !fired.current) {
        fired.current = true;
        cb.current?.();
      }
    };
    const id = window.setInterval(tick, 500);
    tick();
    return () => window.clearInterval(id);
  }, [remainingS]);
  return left;
}

export const formatClock = (s: number): string => {
  const h = Math.floor(s / 3600),
    m = Math.floor((s % 3600) / 60),
    sec = s % 60;
  const mm = String(m).padStart(2, '0'),
    ss = String(sec).padStart(2, '0');
  return h > 0 ? `${h}:${mm}:${ss}` : `${mm}:${ss}`;
};
