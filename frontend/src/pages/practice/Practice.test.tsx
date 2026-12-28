import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '../../services/api';
import { session, subjectsFixture } from '../../test/fixtures';

vi.mock('../../services/api', async () => {
  const actual = await vi.importActual<typeof import('../../services/api')>('../../services/api');
  return { ...actual, api: { subjects: vi.fn(), createSession: vi.fn() } };
});
import { api } from '../../services/api';
import { Practice } from './Practice';

const show = () =>
  render(
    <MemoryRouter initialEntries={['/practice']}>
      <Routes>
        <Route path="/practice" element={<Practice />} />
        <Route path="/session/:id" element={<p>session page</p>} />
      </Routes>
    </MemoryRouter>,
  );
beforeEach(() => {
  vi.resetAllMocks();
  vi.mocked(api.subjects).mockResolvedValue(subjectsFixture());
  vi.mocked(api.createSession).mockResolvedValue(session({ id: 5 }));
});

describe('Practice page', () => {
  it('starts mixed practice with the chosen count and difficulty', async () => {
    show();
    const count = await screen.findByLabelText('Number of questions');
    await userEvent.clear(count);
    await userEvent.type(count, '15');
    await userEvent.selectOptions(screen.getByLabelText('Difficulty'), '3');
    await userEvent.click(screen.getByRole('button', { name: 'Start' }));
    expect(api.createSession).toHaveBeenCalledWith({
      mode: 'mixed',
      count: 15,
      label: 'Mixed practice',
      difficulty: 3,
    });
    expect(await screen.findByText('session page')).toBeInTheDocument();
  });
  it('clamps the count to 1..200', async () => {
    show();
    const count = await screen.findByLabelText('Number of questions');
    await userEvent.clear(count);
    await userEvent.type(count, '999');
    await userEvent.tab();
    expect(count).toHaveValue(200);
    await userEvent.clear(count);
    await userEvent.tab();
    expect(count).toHaveValue(1);
  });
  it('topic mode sends the selected topic, defaulting to the first of the subject', async () => {
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'One topic' }));
    await userEvent.click(screen.getByRole('button', { name: 'Start' }));
    expect(vi.mocked(api.createSession).mock.calls[0][0]).toMatchObject({ mode: 'topic', topic_code: 'A1' });
  });
  it('changing the subject changes the topics offered', async () => {
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'One topic' }));
    await userEvent.selectOptions(screen.getByLabelText('Subject'), 'B');
    await userEvent.click(screen.getByRole('button', { name: 'Start' }));
    expect(vi.mocked(api.createSession).mock.calls[0][0]).toMatchObject({ topic_code: 'B1' });
  });
  it('mock examination has a fixed length and no count, timer or difficulty fields', async () => {
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'Mock examination' }));
    expect(screen.queryByLabelText('Number of questions')).toBeNull();
    expect(screen.queryByLabelText('Difficulty')).toBeNull();
    await userEvent.click(screen.getByRole('button', { name: 'Start' }));
    expect(api.createSession).toHaveBeenCalledWith({ mode: 'mock', count: undefined, label: 'Mock examination' });
  });
  it('sends a timer when one is typed', async () => {
    show();
    await userEvent.type(await screen.findByLabelText(/Timer in minutes/), '25');
    await userEvent.click(screen.getByRole('button', { name: 'Start' }));
    expect(vi.mocked(api.createSession).mock.calls[0][0]).toMatchObject({ minutes: 25 });
  });
  it('shows the error and lets the person try again', async () => {
    vi.mocked(api.createSession).mockRejectedValueOnce(new ApiError('Not enough questions', 400));
    show();
    await userEvent.click(await screen.findByRole('button', { name: 'Start' }));
    expect(await screen.findByText('Not enough questions')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Start' })).toBeEnabled();
  });
});
