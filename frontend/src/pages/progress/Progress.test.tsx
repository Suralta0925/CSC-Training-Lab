import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { analytics, leafStat } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { analytics: vi.fn() } };
});
import { api } from '../../services/api';
import { Progress } from './Progress';

const show = () =>
  render(
    <MemoryRouter>
      <Progress />
    </MemoryRouter>,
  );
beforeEach(() => vi.resetAllMocks());

describe('Progress page', () => {
  it('shows totals, streak, daily accuracy, subjects and error causes', async () => {
    vi.mocked(api.analytics).mockResolvedValue(analytics());
    show();
    expect(await screen.findByText('Day study streak')).toBeInTheDocument();
    expect(screen.getByText('Day study streak').previousElementSibling).toHaveTextContent('3');
    expect(screen.getAllByText('60%').length).toBeGreaterThan(0);
    expect(screen.getByTitle('2026-12-23: 4 of 6 correct')).toBeInTheDocument();
    expect(screen.getByText(/1 of 81 categories tried/)).toBeInTheDocument();
    expect(screen.getByText('Careless mistake')).toBeInTheDocument();
    expect(screen.getByText(/3,420 stored practice questions across 473/)).toBeInTheDocument();
  });
  it('links each weak category to its practice page and caps the table at 15 until expanded', async () => {
    const many = Array.from({ length: 20 }, (_, i) => leafStat({ key: `A1/Cat ${i}`, name: `Cat ${i}` }));
    vi.mocked(api.analytics).mockResolvedValue(analytics({ leaves: many }));
    show();
    const table = await screen.findByRole('table');
    expect(within(table).getAllByRole('row')).toHaveLength(16);
    expect(within(table).getByRole('link', { name: 'Cat 0' })).toHaveAttribute('href', '/category?key=A1%2FCat%200');
    await userEvent.click(screen.getByRole('button', { name: 'Show all 20' }));
    expect(within(table).getAllByRole('row')).toHaveLength(21);
  });
  it('shows friendly empty states for a new learner', async () => {
    vi.mocked(api.analytics).mockResolvedValue(
      analytics({
        attempts: 0,
        correct: 0,
        accuracy: null,
        first_attempt_accuracy: null,
        streak: 0,
        by_day: [],
        leaves: [],
        error_causes: [],
      }),
    );
    show();
    expect(await screen.findByText(/Answer some questions to see your daily accuracy/)).toBeInTheDocument();
    expect(screen.getByText('Nothing practiced yet.')).toBeInTheDocument();
    expect(screen.queryByText('Why mistakes happen')).not.toBeInTheDocument();
  });
  it('offers a retry when the server cannot be reached', async () => {
    vi.mocked(api.analytics).mockRejectedValueOnce(new ApiError('Cannot reach the local server.', 0));
    show();
    expect(await screen.findByRole('alert')).toHaveTextContent('Cannot reach the local server.');
    vi.mocked(api.analytics).mockResolvedValue(analytics());
    await userEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(await screen.findByText('Day study streak')).toBeInTheDocument();
  });
});
