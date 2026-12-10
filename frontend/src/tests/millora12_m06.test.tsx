// frontend/src/tests/millora12_m06.test.tsx
import { describe, expect, test } from 'vitest';
import { render, screen } from '@testing-library/react';
import NoteStats from '../components/NoteStats';
import { countByTag } from '../utils/stats';
import type { Note } from '../types';

const sampleNotes: Note[] = [
  { id: 1, title: 'Nota 1', content: 'C1', tag: 'frontend' },
  { id: 2, title: 'Nota 2', content: 'C2', tag: 'backend' },
  { id: 3, title: 'Nota 3', content: 'C3', tag: 'frontend' },
];

describe('countByTag', () => {
  test('recompte correcte per etiqueta', () => {
    const stats = countByTag(sampleNotes);
    expect(stats).toEqual({ backend: 1, frontend: 2 });
  });

  test('retorna objecte buit si no hi ha notes', () => {
    expect(countByTag([])).toEqual({});
  });
});

describe('NoteStats', () => {
  test('renderitza les etiquetes ordenades alfabèticament amb el total', () => {
    render(<NoteStats notes={sampleNotes} />);
    const listItems = screen.getAllByRole('listitem');
    expect(listItems).toHaveLength(2);
    expect(listItems[0]).toHaveTextContent('backend: 1');
    expect(listItems[1]).toHaveTextContent('frontend: 2');
  });

  test('si no hi ha notes mostra missatge buit', () => {
    render(<NoteStats notes={[]} />);
    expect(screen.getByText('Sense etiquetes')).toBeInTheDocument();
  });
});