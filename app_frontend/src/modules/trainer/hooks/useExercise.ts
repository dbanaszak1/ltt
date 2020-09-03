import { useQuery } from '@tanstack/react-query'
import { api } from '../../../shared/utils/api'
import type { Exercise } from '../types'

export const useExercise = (slug: string) =>
  useQuery({
    queryKey: ['exercise', slug],
    queryFn: () => api<Exercise>(`/exercises/${encodeURIComponent(slug)}`),
  })
