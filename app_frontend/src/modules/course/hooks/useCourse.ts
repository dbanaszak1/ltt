import { useQuery } from '@tanstack/react-query'
import { api } from '../../../shared/utils/api'
import type { Module } from '../types'

export const useCourse = () =>
  useQuery({
    queryKey: ['course'],
    queryFn: () => api<Module[]>('/course'),
  })
