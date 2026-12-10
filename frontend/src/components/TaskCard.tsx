// frontend/src/components/TaskCard.tsx
import type { Task } from '../types';

interface TaskCardProps {
  task: Task;
}

export default function TaskCard({ task }: TaskCardProps) {
  return (
    <div>
      <p>{task.title}</p>
      <span>{task.done ? 'Feta' : 'Pendent'}</span>
    </div>
  );
}