import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { formatClock, useCountdown } from './useCountdown';

describe('formatClock', () => {
  it('formats minutes and hours', () => {
    expect(formatClock(65)).toBe('01:05');
    expect(formatClock(3 * 3600 + 7 * 60 + 9)).toBe('3:07:09');
    expect(formatClock(0)).toBe('00:00');
  });
});

describe('useCountdown', () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });
  afterEach(() => {
    vi.useRealTimers();
  });

  it('counts down and calls onExpire exactly once', () => {
    const onExpire = vi.fn();
    const { result } = renderHook(() => useCountdown(3, onExpire));
    expect(result.current).toBe(3);
    act(() => {
      vi.advanceTimersByTime(1500);
    });
    expect(result.current).toBeLessThanOrEqual(2);
    expect(onExpire).not.toHaveBeenCalled();
    act(() => {
      vi.advanceTimersByTime(5000);
    });
    expect(result.current).toBe(0);
    expect(onExpire).toHaveBeenCalledTimes(1);
  });

  it('returns null and never fires when there is no timer', () => {
    const onExpire = vi.fn();
    const { result } = renderHook(() => useCountdown(null, onExpire));
    act(() => {
      vi.advanceTimersByTime(10000);
    });
    expect(result.current).toBeNull();
    expect(onExpire).not.toHaveBeenCalled();
  });

  it('restarts from a new server value', () => {
    const { result, rerender } = renderHook(({ s }) => useCountdown(s), { initialProps: { s: 100 as number | null } });
    act(() => {
      vi.advanceTimersByTime(10000);
    });
    expect(result.current).toBeLessThanOrEqual(90);
    rerender({ s: 500 });
    expect(result.current).toBe(500);
  });
});
