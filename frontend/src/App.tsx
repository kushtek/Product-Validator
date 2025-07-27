import { Routes, Route } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import Layout from './components/layout/Layout'
import HomePage from './pages/HomePage'
import ValidationPage from './pages/ValidationPage'
import DashboardPage from './pages/DashboardPage'
import HistoryPage from './pages/HistoryPage'

const antdTheme = {
  token: {
    colorPrimary: '#3b82f6',
    colorSuccess: '#22c55e',
    colorWarning: '#f59e0b',
    colorError: '#ef4444',
    borderRadius: 8,
    fontFamily: 'Inter, system-ui, sans-serif',
  },
}

function App() {
  return (
    <ConfigProvider theme={antdTheme}>
      <Layout>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/validate" element={<ValidationPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/history" element={<HistoryPage />} />
        </Routes>
      </Layout>
    </ConfigProvider>
  )
}

export default App
