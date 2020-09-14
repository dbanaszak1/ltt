import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import HomePage from './modules/course/pages/HomePage'
import ModulePage from './modules/course/pages/ModulePage'
import ExercisePage from './modules/trainer/pages/ExercisePage'
import ScrollToTop from './shared/components/ScrollToTop'
import Layout from './shared/pages/Layout'
import NoPage from './shared/pages/NoPage'
import { ApiError } from './shared/utils/api'

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      // a missing exercise will not appear on the second try
      retry: (failures, error) =>
        !(error instanceof ApiError && error.status === 404) && failures < 2,
      refetchOnWindowFocus: false,
    },
  },
})

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <ScrollToTop />
        <Routes>
          <Route path="/" element={<Layout />}>
            <Route index element={<HomePage />} />
            <Route path="training/:moduleSlug" element={<ModulePage />} />
            <Route path="exercise/:exerciseSlug" element={<ExercisePage />} />
            <Route path="*" element={<NoPage />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  )
}

export default App
