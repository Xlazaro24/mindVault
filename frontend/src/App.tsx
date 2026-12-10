// frontend/src/App.tsx
import Header from './components/Header';
import NoteList from './components/NoteList';
import NoteStats from './components/NoteStats';
import TaskCard from './components/TaskCard';
import type { Note, Task } from './types';

const initialNotes: Note[] = [
  {
    id: 1,
    title: 'Aprendre React',
    content: 'JSX, components i props',
    tag: 'frontend',
  },
  {
    id: 2,
    title: 'Recordar SQLModel',
    content: 'Modelat de BBDD amb Python',
    tag: 'backend',
  },
  {
    id: 3,
    title: 'Estudiar UX',
    content: 'Principis de disseny visual',
    tag: 'disseny',
  },
];

const sampleTask: Task = {
  id: 1,
  title: 'Repassar JSX',
  done: false,
};

export default function App() {
  return (
    <div>
      <Header />
      <main>
        <h2>Notes</h2>
        <NoteList notes={initialNotes} />
        <NoteStats notes={initialNotes} />

        <h2>Tasques</h2>
        <TaskCard task={sampleTask} />
      </main>
    </div>
  );
}