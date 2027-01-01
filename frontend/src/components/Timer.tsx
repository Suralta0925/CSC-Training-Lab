import { formatClock, useCountdown } from '../hooks/useCountdown';

export function Timer({ remainingS, onExpire }: { remainingS: number | null; onExpire: () => void }) {
  const left = useCountdown(remainingS, onExpire);
  if (left === null) return null;
  const low = left < 300;
  return (
    <>
      <div className={'timer' + (low ? ' low' : '')} role="timer" aria-label="Time remaining">
        {formatClock(left)}
        {low && <span className="timer-note">under 5 min</span>}
      </div>
      {/* One short announcement when time gets low; the clock itself is not announced every second. */}
      <p className="sr-only" role="status">
        {low ? 'Less than 5 minutes left.' : ''}
      </p>
    </>
  );
}
