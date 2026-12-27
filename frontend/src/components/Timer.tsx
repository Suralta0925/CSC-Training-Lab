import { formatClock, useCountdown } from '../hooks/useCountdown';

export function Timer({ remainingS, onExpire }: { remainingS: number | null; onExpire: () => void }) {
  const left = useCountdown(remainingS, onExpire);
  if (left === null) return null;
  return (
    <div className={'timer' + (left < 300 ? ' low' : '')} role="timer" aria-label="Time remaining">
      {formatClock(left)}
    </div>
  );
}
