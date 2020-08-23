const API_URL = '/api/v1'

export class ApiError extends Error {
  readonly status: number

  constructor(status: number) {
    super(`API responded with ${status}`)
    this.status = status
  }
}

export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    ...init,
    headers: { 'Content-Type': 'application/json' },
  })
  if (!response.ok) throw new ApiError(response.status)
  return response.json()
}
