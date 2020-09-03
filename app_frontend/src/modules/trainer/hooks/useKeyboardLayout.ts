import { useQuery } from '@tanstack/react-query'
import { api } from '../../../shared/utils/api'
import type { KeyboardLayout } from '../types'

export const useKeyboardLayout = () =>
  useQuery({
    queryKey: ['keyboard'],
    queryFn: () => api<KeyboardLayout>('/keyboard'),
    staleTime: Infinity,
  })
