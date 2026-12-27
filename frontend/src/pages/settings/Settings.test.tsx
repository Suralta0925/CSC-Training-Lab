import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return {
    ...actual,
    api: {
      health: vi.fn(),
      backups: vi.fn(),
      resetProgress: vi.fn(),
      exportData: vi.fn(),
      createBackup: vi.fn(),
      restoreBackup: vi.fn(),
    },
  };
});
import { api, ApiError } from '../../services/api';
import { Settings } from './Settings';

beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.health).mockResolvedValue({
    status: 'ok',
    database: 'ok',
    wordnet: { available: true, message: 'ready' },
  });
  vi.mocked(api.backups).mockResolvedValue([]);
});
const show = () =>
  render(
    <MemoryRouter>
      <Settings theme="system" setTheme={() => {}} />
    </MemoryRouter>,
  );

describe('Settings: reset progress', () => {
  it('keeps the delete button disabled until RESET is typed exactly, then reports the backup', async () => {
    vi.mocked(api.resetProgress).mockResolvedValue({ sessions: 2, answers: 7, backup: 'csc_x_before_reset.db' });
    show();
    const btn = await screen.findByRole('button', { name: 'Delete all progress' });
    expect(btn).toBeDisabled();
    await userEvent.type(screen.getByLabelText(/Type RESET/), 'reset');
    expect(btn).toBeDisabled();
    await userEvent.clear(screen.getByLabelText(/Type RESET/));
    await userEvent.type(screen.getByLabelText(/Type RESET/), 'RESET');
    expect(btn).toBeEnabled();
    await userEvent.click(btn);
    expect(api.resetProgress).toHaveBeenCalledWith('RESET');
    expect(
      await screen.findByText(/Deleted 2 sessions and 7 answers\. Backup: csc_x_before_reset\.db/),
    ).toBeInTheDocument();
    expect(screen.getByLabelText(/Type RESET/)).toHaveValue('');
  });
  it('shows the server error and does not claim success', async () => {
    vi.mocked(api.resetProgress).mockRejectedValue(new ApiError('Disk is full.', 500));
    show();
    await userEvent.type(await screen.findByLabelText(/Type RESET/), 'RESET');
    await userEvent.click(screen.getByRole('button', { name: 'Delete all progress' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Disk is full.');
    expect(screen.queryByText(/Deleted/)).not.toBeInTheDocument();
  });
});
