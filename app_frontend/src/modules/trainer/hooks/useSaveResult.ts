import { useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../../../shared/utils/api'
import type { Result } from '../types'

interface ResultPayload {
  exercise_slug: string
  errors: number
  duration_ms: number
}

export const useSaveResult = () => {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (payload: ResultPayload) =>
      api<Result>('/results', { method: 'POST', body: JSON.stringify(payload), keepalive: true }),
    onSuccess: (_, { exercise_slug }) =>
      Promise.all([
        queryClient.invalidateQueries({ queryKey: ['course'] }),
        queryClient.invalidateQueries({ queryKey: ['exercise', exercise_slug] }),
      ]),
  })
}
