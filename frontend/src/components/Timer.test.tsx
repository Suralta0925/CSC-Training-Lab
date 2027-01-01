import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { Timer } from './Timer';

describe('Timer', () => {
  it('shows nothing without a time limit', () => {
    const { container } = render(<Timer remainingS={null} onExpire={vi.fn()} />);
    expect(container).toBeEmptyDOMElement();
  });
  it('shows the clock without a warning while there is plenty of time', () => {
    render(<Timer remainingS={3600} onExpire={vi.fn()} />);
    expect(screen.getByRole('timer')).toHaveTextContent('1:00:00');
    expect(screen.queryByText('under 5 min')).toBeNull();
  });
  it('says so in words, not only in colour, when under five minutes remain', () => {
    render(<Timer remainingS={120} onExpire={vi.fn()} />);
    expect(screen.getByText('under 5 min')).toBeInTheDocument();
    expect(screen.getByRole('status')).toHaveTextContent('Less than 5 minutes left.');
  });
});
