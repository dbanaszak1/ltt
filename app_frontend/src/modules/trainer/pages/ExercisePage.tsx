import { useParams } from 'react-router-dom'
import QueryStatus from '../../../shared/components/QueryStatus'
import Trainer from '../components/Trainer'
import { useExercise } from '../hooks/useExercise'
import { useKeyboardLayout } from '../hooks/useKeyboardLayout'

export default function ExercisePage() {
  const { exerciseSlug = '' } = useParams()
  const exercise = useExercise(exerciseSlug)
  const keyboard = useKeyboardLayout()

  if (!exercise.data || !keyboard.data) {
    const retry = () => {
      exercise.refetch()
      keyboard.refetch()
    }
    return <QueryStatus error={exercise.error ?? keyboard.error} onRetry={retry} />
  }
  // the key gives every exercise a fresh session
  return <Trainer key={exerciseSlug} exercise={exercise.data} layout={keyboard.data} />
}
