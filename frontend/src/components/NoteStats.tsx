// frontend/src/components/NoteStats.tsx
import type { Note } from '../types';
import { countByTag } from '../utils/stats';

interface NoteStatsProps {
  notes: Note[];
}

export default function NoteStats({ notes }: NoteStatsProps) {
  const stats = countByTag(notes);
  const tags = Object.keys(stats).sort();

  if (tags.length === 0) {
    return <p>Sense etiquetes</p>;
  }

  return (
    <section aria-label="Resum per etiqueta">
      <h3>Resum per etiqueta</h3>
      <ul>
        {tags.map((tag) => (
          <li key={tag}>
            {tag}: {stats[tag]}
          </li>
        ))}
      </ul>
    </section>
  );
}