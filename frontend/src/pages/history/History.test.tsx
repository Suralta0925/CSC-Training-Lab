import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { summary } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { history: vi.fn() } };
});
import { api } from '../../services/api';
import { History } from './History';

const show = () =>
  render(
    <MemoryRouter>
      <History />
    </MemoryRouter>,
  );
beforeEach(() => vi.resetAllMocks());

describe('History page', () => {
  it('lists finished attempts with score and a review link, and unfinished ones with a resume link', async () => {
    vi.mocked(api.history).mockResolvedValue([
      summary(),
      summary({ id: 2, label: 'Topic', submitted_at: null, score: null }),
    ]);
    show();
    expect(await screen.findByText('Mixed practice')).toBeInTheDocument();
    expect(screen.getByText('7/10')).toBeInTheDocument();
    expect(screen.getByText('70%')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Review' })).toHaveAttribute('href', '/session/1');
    expect(screen.getByText('In progress')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Resume' })).toHaveAttribute('href', '/session/2');
  });
  it('says so when there are no attempts', async () => {
    vi.mocked(api.history).mockResolvedValue([]);
    show();
    expect(await screen.findByText('No sessions yet. Your practice sessions will be listed here.')).toBeInTheDocument();
  });
  it('shows the error and retries', async () => {
    vi.mocked(api.history).mockRejectedValueOnce(new ApiError('Server is down', 500)).mockResolvedValue([]);
    show();
    expect(await screen.findByText('Server is down')).toBeInTheDocument();
    await userEvent.click(await screen.findByRole('button', { name: /try again|retry/i }));
    expect(await screen.findByText('No sessions yet. Your practice sessions will be listed here.')).toBeInTheDocument();
  });
});
